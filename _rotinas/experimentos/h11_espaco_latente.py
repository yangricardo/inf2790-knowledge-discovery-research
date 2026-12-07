"""Hipótese 11: embeddings de título, palavras-chave e resumo, espaço latente (UMAP) e novos agrupamentos (HDBSCAN).

Roda no ambiente à parte ~/.venvs/embeddings (ver embeddings_requirements.txt), de dentro do repositório:

  ~/.venvs/embeddings/Scripts/python -I _rotinas/experimentos/h11_espaco_latente.py            # tudo
  ~/.venvs/embeddings/Scripts/python -I _rotinas/experimentos/h11_espaco_latente.py --autoteste

Lê 05-pesquisa/buscas/brutos/corpus/obras.csv (fora do Git). Grava:
  05-pesquisa/buscas/brutos/embeddings/   vetores, coordenadas por obra, mapa HTML e folha de nomeação (fora do Git)
  05-pesquisa/experimentos/resultados/h11-espaco-latente.json   só agregados, sem resumos
Nada sai da máquina além do download do modelo, na primeira vez.
"""
import argparse
import csv
import hashlib
import json
import math
import re
import sys
import tomllib
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

def _runtime_do_windows() -> None:
    """No Windows com o Visual C++ de 2019 (14.29), o onnxruntime fecha sem aviso ao carregar. O scikit-learn traz
    msvcp140.dll e vcomp140.dll mais novos; carregá-los antes faz o processo usar essas cópias."""
    if sys.platform != "win32":
        return
    import ctypes
    import importlib.util
    spec = importlib.util.find_spec("sklearn")
    if spec and spec.origin:
        libs = Path(spec.origin).parent / ".libs"
        for dll in sorted(libs.glob("*.dll")) if libs.exists() else []:
            ctypes.WinDLL(str(dll))


RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "_rotinas"))
from voyant import EMBUTIDA, resumo_limpo, limpo  # noqa: E402

BUSCAS = RAIZ / "05-pesquisa/buscas"
OBRAS = BUSCAS / "brutos/corpus/obras.csv"
SAIDA = BUSCAS / "brutos/embeddings"
RESULTADO = RAIZ / "05-pesquisa/experimentos/resultados/h11-espaco-latente.json"
MODELO = "BAAI/bge-small-en-v1.5"
SEMENTE, SEMENTES_EXTRAS = 20261203, (20261204, 20261205)

# Os quatro clusters do slide 6 ("Clusters Temáticos · Parte 1") e o grupo do vocabulário de cada um.
# Termos a mais: os nomeados no próprio slide que não estão no vocabulário.
CLUSTERS = (
    ("ontologias", "Ontologias e Bases", "artefatos", ["methontology", "ontology construction", "ontology engineering", "LLMs4OL"]),
    ("integracao", "Integração e Entidades", "integracao", []),
    ("curadoria", "Curadoria e Qualidade", "curadoria", ["Cleanlab", "SemDeDup", "DCA-Bench", "FAIR data"]),
    ("governanca", "Governança e Proveniência", "governanca", ["ProVe", "data contracts"]),
)
SEM = "sem_classificacao"
PESOS = {"titulo": 3, "palavras": 2, "resumo": 1}
LIMIAR = 3
FORA = {"dataset", "software", "editorial", "erratum", "retraction", "peer-review", "supplementary-materials",
        "study-registration", "paratext", "reference-entry", "standard", "letter", "lettersandcomments", "other",
        "conference review", "retracted", "note"}
CATEGORIA_ARXIV = re.compile(r"^[a-z\-]+(\.[a-zA-Z\-]+)+$")
ACADEMICAS = set("""paper study approach propose proposed method methods results result based using use used work
also new show shows present presents article research model models data system systems framework provide provides
however two one three various different well can may within across including address existing approaches""".split())


# ---------- texto ----------

def norm(s: str) -> str:
    return " ".join(re.sub(r"[-_/]", " ", s.lower()).split())


def padrao(termo: str) -> re.Pattern:
    """Sigla (tem maiúscula depois da 1ª letra) casa com caixa; o resto, sem caixa, com plural simples."""
    sigla = any(c.isupper() for c in termo[1:]) or termo.isupper()
    nucleo = re.escape(termo if sigla else norm(termo)).replace(r"\ ", r"[\s\-]+")
    return re.compile(rf"(?<![\w]){nucleo}(?:s|es)?(?![\w])", 0 if sigla else re.I)


def ler_equivalencias() -> dict:
    d = tomllib.loads((BUSCAS / "equivalencias-de-palavras.toml").read_text(encoding="utf-8"))["equivalencias"]
    return {norm(v): k for k, vs in d.items() for v in vs}


def palavras_normalizadas(campo: str, equiv: dict) -> list:
    vistos, fica = set(), []
    for p in (x.strip() for x in campo.split("|")):
        if not p or CATEGORIA_ARXIV.match(p):
            continue
        n = norm(re.sub(r"\s*\([^)]*\)\s*$", "", p))
        n = equiv.get(n, n)
        if n not in vistos:
            vistos.add(n)
            fica.append(n)
    return fica[:15]


def texto_b(titulo: str, palavras: list, resumo: str) -> str:
    partes = [f"Title: {titulo}"]
    if palavras:
        partes.append("Keywords: " + "; ".join(palavras))
    partes.append(f"Abstract: {resumo}")
    return "\n".join(partes)


def obra_id(r: dict) -> str:
    for campo, nome in (("doi", "doi"), ("arxiv_id", "arxiv"), ("scopus_eid", "eid"), ("openalex_id", "openalex"), ("s2_id", "s2")):
        v = r.get(campo, "").strip().lower()
        if v:
            return "O-" + hashlib.sha256(f"{nome}:{v}".encode()).hexdigest()[:16]
    return "O-" + hashlib.sha256(("titulo:" + norm(r["title"]) + "|" + r.get("year", "")).encode()).hexdigest()[:16]


def preparar(linhas: list) -> tuple:
    equiv = ler_equivalencias()
    saem = Counter()
    obras, vistos_id, vistos_inicio = [], set(), set()
    for r in linhas:
        tipos = {t.strip().lower() for t in r.get("document_type", "").split(",")}
        resumo = resumo_limpo(r.get("abstract", ""))
        titulo = limpo(r.get("title", ""))
        if tipos & FORA:
            saem["tipo que não é estudo"] += 1
            continue
        if len(resumo) < 200 or not titulo:
            saem["sem resumo ou resumo curto"] += 1
            continue
        inicio = norm(resumo[:400])
        if inicio in vistos_inicio:
            saem["resumo-modelo repetido"] += 1
            continue
        oid = obra_id(r)
        if oid in vistos_id:
            saem["obra repetida no corpus"] += 1
            continue
        vistos_inicio.add(inicio)
        vistos_id.add(oid)
        palavras = palavras_normalizadas(r.get("keywords", ""), equiv)
        texto = texto_b(titulo, palavras, resumo)
        obras.append(dict(obra_id=oid, titulo=titulo, ano=r.get("year", ""), doi=r.get("doi", ""), veiculo=limpo(r.get("source_title", "")),
                          bases=" | ".join(sorted(b.strip() for b in r.get("databases", "").split("|") if b.strip())),
                          buscas=" | ".join(sorted(q.strip().split("@")[0] for q in r.get("query_ids", "").split("|") if q.strip())),
                          periodo=r.get("period", ""), palavras=palavras, resumo=resumo, texto=texto,
                          hash=hashlib.sha256(texto.encode()).hexdigest()[:16]))
    return obras, dict(saem)


# ---------- clusters do slide 6 ----------

def dicionarios() -> dict:
    grupos = {g["id"]: g["termos"] for g in tomllib.loads((RAIZ / "05-pesquisa/vocabulario/grupos-de-busca.toml").read_text(encoding="utf-8"))["grupo"]}
    return {cid: [(t, padrao(t)) for t in dict.fromkeys(grupos[gid] + extras)] for cid, _, gid, extras in CLUSTERS}


def classificar(obra: dict, dic: dict) -> dict:
    campos = {"titulo": obra["titulo"], "palavras": "; ".join(obra["palavras"]), "resumo": obra["resumo"]}
    pontos, achados = {}, {}
    for cid, termos in dic.items():
        soma, quais = 0, []
        for termo, rx in termos:
            p = max((PESOS[c] for c, txt in campos.items() if rx.search(txt)), default=0)
            if p:
                soma += p
                quais.append(termo)
        pontos[cid], achados[cid] = soma, quais
    rotulos = [c for c, s in pontos.items() if s >= LIMIAR]
    pred = max(rotulos, key=lambda c: (pontos[c], -list(pontos).index(c))) if rotulos else SEM
    return dict(pontos=pontos, rotulos=rotulos, predominante=pred, termos=achados)


# ---------- vetores e agrupamento ----------

def embeddings(obras: list):
    import numpy as np
    SAIDA.mkdir(parents=True, exist_ok=True)
    cache_arq = SAIDA / f"vetores_{MODELO.split('/')[-1]}_B.npz"
    cache = {}
    if cache_arq.exists():
        z = np.load(cache_arq, allow_pickle=False)
        cache = {f"{k}|{h}": v for k, h, v in zip(z["obra_id"], z["hash"], z["vetores"])}
    faltam = [o for o in obras if f"{o['obra_id']}|{o['hash']}" not in cache]
    textos = [o["texto"] for o in faltam]
    try:  # torch: GPU no Mac (mps) ou NVIDIA (cuda); no Windows desta máquina o torch não carrega
        import torch
        from sentence_transformers import SentenceTransformer
        disp = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
        disp = f"sentence-transformers/{disp}"
        calcular = lambda: SentenceTransformer(MODELO, device=disp.split("/")[1]).encode(
            textos, batch_size=64, normalize_embeddings=True, show_progress_bar=False)
    except (ImportError, OSError):
        from fastembed import TextEmbedding
        disp = "fastembed-onnx/cpu"

        def calcular():
            v = np.array(list(TextEmbedding(MODELO).embed(textos, batch_size=64)), dtype="float32")
            return v / np.linalg.norm(v, axis=1, keepdims=True)
    print(f"embeddings: {len(obras) - len(faltam)} em cache, {len(faltam)} a calcular em {disp}")
    if faltam:
        for o, x in zip(faltam, calcular()):
            cache[f"{o['obra_id']}|{o['hash']}"] = x
    X = np.stack([cache[f"{o['obra_id']}|{o['hash']}"] for o in obras]).astype("float32")
    np.savez_compressed(cache_arq, obra_id=np.array([o["obra_id"] for o in obras]), hash=np.array([o["hash"] for o in obras]), vetores=X)
    return X, disp


def latente(X, semente: int, dim: int = 12, vizinhos: int = 15, min_dist: float = 0.0):
    import umap
    return umap.UMAP(n_components=dim, n_neighbors=vizinhos, min_dist=min_dist, metric="cosine", random_state=semente).fit_transform(X)


def agrupar(Z, minimo: int, selecao: str = "eom"):
    import hdbscan
    m = hdbscan.HDBSCAN(min_cluster_size=minimo, min_samples=10, cluster_selection_method=selecao, prediction_data=False)
    return m.fit_predict(Z), m.probabilities_


def metricas(Z, rot) -> dict:
    import numpy as np
    from sklearn.metrics import silhouette_score
    from hdbscan.validity import validity_index
    ok = rot >= 0
    out = dict(grupos=int(len(set(rot[ok]))), ruido=round(float((~ok).mean()), 4))
    if out["grupos"] >= 2:
        out["silhueta"] = round(float(silhouette_score(Z[ok], rot[ok])), 4)
        try:
            out["dbcv"] = round(float(validity_index(Z.astype("float64"), rot)), 4)
        except Exception as e:  # o DBCV falha em alguns grupos degenerados
            out["dbcv"] = None
            out["dbcv_erro"] = str(e)[:120]
    return out


def ctfidf(textos_por_grupo: dict, n: int = 10) -> dict:
    from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
    import numpy as np
    chaves = list(textos_por_grupo)
    vazias = list(set(ENGLISH_STOP_WORDS) | EMBUTIDA | ACADEMICAS)
    cv = CountVectorizer(ngram_range=(1, 2), stop_words=vazias, min_df=min(3, len(chaves)), token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z0-9\-]+\b")
    M = cv.fit_transform([" ".join(textos_por_grupo[k]) for k in chaves]).astype("float64")
    tf = M.multiply(1 / np.maximum(M.sum(axis=1), 1)).tocsr()
    media = M.sum() / len(chaves)
    idf = np.log(1 + media / np.maximum(np.asarray(M.sum(axis=0)).ravel(), 1))
    W = tf.multiply(idf).tocsr()
    voc = np.array(cv.get_feature_names_out())
    return {k: [str(t) for t in voc[np.argsort(-W[i].toarray().ravel())[:n]]] for i, k in enumerate(chaves)}


def resumo_grupos(obras, X, rot, prob, campo_grupo: str, extra_chave=None) -> list:
    import numpy as np
    grupos = defaultdict(list)
    for i, g in enumerate(rot):
        grupos[int(g)].append(i)
    textos = {g: [obras[i]["titulo"] + ". " + obras[i]["resumo"] for i in idx] for g, idx in grupos.items() if g >= 0}
    termos = ctfidf(textos) if len(textos) >= 2 else {g: [] for g in textos}
    saida = []
    for g, idx in sorted(grupos.items()):
        c = X[idx].mean(axis=0)
        c = c / (np.linalg.norm(c) or 1)
        ordem = np.argsort(-(X[idx] @ c))[:5]
        anos = [int(obras[i]["ano"]) for i in idx if obras[i]["ano"].isdigit()]
        saida.append(dict(
            grupo=g, n=len(idx), termos=termos.get(g, []),
            centrais=[{"obra_id": obras[idx[j]]["obra_id"], "titulo": obras[idx[j]]["titulo"], "ano": obras[idx[j]]["ano"]} for j in ordem],
            slide6=dict(Counter(obras[i]["predominante"] for i in idx)),
            bases=dict(Counter(obras[i]["bases"] for i in idx).most_common(6)),
            pos_2023=round(sum(1 for a in anos if a >= 2023) / max(len(anos), 1), 3),
            ano_mediano=sorted(anos)[len(anos) // 2] if anos else None,
            coesao=round(float((X[idx] @ c).mean()), 4)))
    return saida


# ---------- grafo ----------

def grafo_knn(X, k: int = 10):
    import numpy as np
    from sklearn.neighbors import NearestNeighbors
    nn = NearestNeighbors(n_neighbors=k + 1, metric="cosine").fit(X)
    dist, ind = nn.kneighbors(X)
    viz = [set(ind[i, 1:]) for i in range(len(X))]
    arestas = []
    for i in range(len(X)):
        for j, d in zip(ind[i, 1:], dist[i, 1:]):
            if i < j and i in viz[j]:
                arestas.append((int(i), int(j), round(1 - float(d), 4)))
    return arestas


def grafo_macro(rot, arestas, X) -> list:
    import numpy as np
    cruz = Counter()
    tam = Counter(int(g) for g in rot)
    for i, j, _ in arestas:
        a, b = int(rot[i]), int(rot[j])
        if a >= 0 and b >= 0 and a != b:
            cruz[tuple(sorted((a, b)))] += 1
    cent = {}
    for g in tam:
        if g >= 0:
            c = X[rot == g].mean(axis=0)
            cent[g] = c / (np.linalg.norm(c) or 1)
    saida = []
    for (a, b), n in cruz.items():
        saida.append(dict(a=a, b=b, ligacoes=n, forca=round(n / math.sqrt(tam[a] * tam[b]), 4), cosseno=round(float(cent[a] @ cent[b]), 4)))
    return sorted(saida, key=lambda e: -e["forca"])


# ---------- execução ----------

def rodar() -> int:
    import numpy as np
    from sklearn.metrics import adjusted_rand_score as ari, normalized_mutual_info_score as nmi
    csv.field_size_limit(10**9)
    with OBRAS.open(encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    obras, saem = preparar(linhas)
    print(f"obras: {len(linhas)} no corpus, {len(obras)} entram; saem {saem}")
    dic = dicionarios()
    for o in obras:
        c = classificar(o, dic)
        o.update(predominante=c["predominante"], rotulos=c["rotulos"], pontos=c["pontos"])
    X, dispositivo = embeddings(obras)

    # corpus inteiro
    Z = latente(X, SEMENTE)
    rot, prob = agrupar(Z, 25)
    extras = [agrupar(latente(X, s), 25)[0] for s in SEMENTES_EXTRAS]
    bases = [o["bases"] for o in obras]
    pred = [o["predominante"] for o in obras]
    met = metricas(Z, rot)
    met.update(ari_sementes=[round(ari(rot, e), 4) for e in extras], nmi_bases=round(nmi(bases, rot), 4),
               nmi_slide6=round(nmi(pred, rot), 4), ari_slide6=round(ari(pred, rot), 4))
    met["ari_medio"] = round(sum(met["ari_sementes"]) / len(extras), 4)
    met["criterio"] = dict(ruido=met["ruido"] < 0.30, estabilidade=met["ari_medio"] >= 0.70, vies_de_base=met["nmi_bases"] <= 0.15)
    print("global:", json.dumps(met, ensure_ascii=False))
    grupos = resumo_grupos(obras, X, rot, prob, "global")

    # dentro de cada cluster do slide 6 (pelo rótulo predominante)
    internos = {}
    sub = np.full(len(obras), -2)
    for cid, nome, *_ in CLUSTERS:
        idx = np.array([i for i, o in enumerate(obras) if o["predominante"] == cid])
        if len(idx) < 60:
            internos[cid] = dict(nome=nome, n=int(len(idx)), aviso="poucas obras para agrupar")
            continue
        Zi = latente(X[idx], SEMENTE, vizinhos=min(15, len(idx) - 1))
        ri, pi = agrupar(Zi, max(10, len(idx) // 60))
        sub[idx] = ri
        mi = metricas(Zi, ri)
        mi["ari_sementes"] = [round(ari(ri, agrupar(latente(X[idx], s, vizinhos=min(15, len(idx) - 1)), max(10, len(idx) // 60))[0]), 4) for s in SEMENTES_EXTRAS]
        internos[cid] = dict(nome=nome, n=int(len(idx)), metricas=mi,
                             grupos=resumo_grupos([obras[i] for i in idx], X[idx], ri, pi, cid))
        print(f"{cid}: {len(idx)} obras, {mi['grupos']} grupos, ruído {mi['ruido']}")

    # visual
    Y = latente(X, SEMENTE, dim=2, min_dist=0.1)
    arestas = grafo_knn(X)
    macro = grafo_macro(rot, arestas, X)

    # saídas fora do Git
    with (SAIDA / "obras_latente.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["obra_id", "titulo", "ano", "doi", "bases", "buscas", "slide6", "slide6_rotulos", "grupo", "prob", "subgrupo", "x", "y"])
        for i, o in enumerate(obras):
            w.writerow([o["obra_id"], o["titulo"], o["ano"], o["doi"], o["bases"], o["buscas"], o["predominante"], "|".join(o["rotulos"]),
                        int(rot[i]), round(float(prob[i]), 3), int(sub[i]), round(float(Y[i, 0]), 4), round(float(Y[i, 1]), 4)])
    contagem_slide6 = dict(Counter(pred))
    resultado = dict(
        data=str(date.today()), modelo=MODELO, dispositivo=dispositivo, variante="B (título + palavras-chave normalizadas + resumo)",
        corpus=dict(obras_no_corpus=len(linhas), obras_usadas=len(obras), saem=saem,
                    com_scopus=sum(1 for o in obras if "scopus" in o["bases"])),
        slide6=dict(contagem=contagem_slide6, multirrotulo=sum(1 for o in obras if len(o["rotulos"]) > 1), limiar=LIMIAR, pesos=PESOS,
                    nomes={c[0]: c[1] for c in CLUSTERS}),
        parametros=dict(umap=dict(dim=12, n_neighbors=15, min_dist=0.0, metric="cosine", semente=SEMENTE, sementes_extras=SEMENTES_EXTRAS),
                        hdbscan=dict(min_cluster_size_global=25, min_samples=10, interno="max(10, n/60)"), knn=10),
        global_=dict(metricas=met, grupos=grupos, cruzamento=[dict(slide6=a, grupo=int(b), n=n) for (a, b), n in Counter(zip(pred, rot.tolist())).items()],
                     macro=macro[:200], arestas_knn=len(arestas)),
        internos=internos)
    RESULTADO.parent.mkdir(parents=True, exist_ok=True)
    RESULTADO.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    folha(obras, rot, grupos)
    mapa(obras, rot, prob, sub, Y, arestas, resultado, X)
    print(f"gravado: {RESULTADO.relative_to(RAIZ)} e {SAIDA.relative_to(RAIZ)}/")
    return 0


def folha(obras, rot, grupos) -> None:
    linhas = ["# Folha de nomeação dos novos grupos (hipótese 11)", "",
              "Para cada grupo, leia os títulos e dê um nome curto. Fora do Git: traz títulos de terceiros.", ""]
    por = defaultdict(list)
    for i, g in enumerate(rot):
        por[int(g)].append(obras[i])
    for g in grupos:
        if g["grupo"] < 0:
            continue
        linhas += [f"## Grupo {g['grupo']} ({g['n']} obras)", "", "Termos: " + ", ".join(g["termos"]), "",
                   "Nome dado pelo grupo: ______", ""]
        linhas += [f"- {c['titulo']} ({c['ano']})" for c in g["centrais"]]
        outros = [o for o in por[g["grupo"]] if o["obra_id"] not in {c["obra_id"] for c in g["centrais"]}]
        passo = max(1, len(outros) // 5)
        linhas += [f"- {o['titulo']} ({o['ano']})" for o in outros[::passo][:5]] + [""]
    (SAIDA / "folha-de-nomeacao.md").write_text("\n".join(linhas), encoding="utf-8")


def distancias_aos_centroides(X, rot, grupos) -> dict:
    """Distância de cosseno, em décimos de milésimo, na ordem dos pontos do mapa."""
    import numpy as np

    maiores = sorted((g for g in grupos if g["grupo"] >= 0), key=lambda g: -g["n"])[:10]
    distancias = {}
    for grupo in maiores:
        g = grupo["grupo"]
        centro = X[rot == g].mean(axis=0)
        centro /= np.linalg.norm(centro) or 1
        cossenos = np.clip(X @ centro, -1, 1)  # Os vetores das obras já estão normalizados.
        distancias[g] = np.rint((1 - cossenos) * 10_000).astype(int).tolist()
    return distancias


def mapa(obras, rot, prob, sub, Y, arestas, resultado, X, refinos=None) -> str:
    """Grava o mapa fora do Git e devolve o HTML, sem os resumos ou vetores das obras."""
    modelo = (Path(__file__).with_name("h11_mapa.html")).read_text(encoding="utf-8")
    refinos = refinos or {}
    refino_de = {oid: (int(g), s) for g, r in refinos.items() for oid, s in r["obras"].items()}
    pontos = [[round(float(Y[i, 0]), 3), round(float(Y[i, 1]), 3), int(rot[i]), o["predominante"], o["titulo"], o["ano"],
               o["bases"], o["buscas"], o["doi"], int(sub[i]), round(float(prob[i]), 2),
               refino_de.get(o["obra_id"], (None, None))[1]] for i, o in enumerate(obras)]
    dados = dict(pontos=pontos, arestas=[[i, j] for i, j, _ in arestas], grupos=resultado["global_"]["grupos"],
                 macro=resultado["global_"]["macro"], metricas=resultado["global_"]["metricas"], slide6=resultado["slide6"],
                 internos={k: {kk: vv for kk, vv in v.items() if kk != "grupos"} | {"grupos": [{kk: g[kk] for kk in ("grupo", "n", "termos")} for g in v.get("grupos", [])]}
                           for k, v in resultado["internos"].items()},
                  corpus=resultado["corpus"], data=resultado["data"], modelo=resultado["modelo"],
                  distancias_top=distancias_aos_centroides(X, rot, resultado["global_"]["grupos"]),
                 refinos={g: {k: r[k] for k in ("grupo", "n", "metricas", "grupos")} for g, r in refinos.items()})
    html = modelo.replace("/*__DADOS__*/null", json.dumps(dados, ensure_ascii=False).replace("</", "<\\/"))
    (SAIDA / "mapa-espaco-latente.html").write_text(html, encoding="utf-8")
    return html


# ---------- segunda passada num grupo ----------

def ler_rodada():
    """Obras da última rodada (obras_latente.csv), com os textos refeitos do corpus e os vetores do cache."""
    import numpy as np
    csv.field_size_limit(10**9)
    with (SAIDA / "obras_latente.csv").open(encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    with OBRAS.open(encoding="utf-8", newline="") as f:
        textos = {o["obra_id"]: o for o in preparar(list(csv.DictReader(f)))[0]}
    z = np.load(SAIDA / f"vetores_{MODELO.split('/')[-1]}_B.npz", allow_pickle=False)
    pos = {k: i for i, k in enumerate(z["obra_id"])}
    obras = [dict(textos[r["obra_id"]], predominante=r["slide6"]) for r in linhas]
    X = z["vetores"][[pos[r["obra_id"]] for r in linhas]]
    return linhas, obras, X


def refinar(grupo: int) -> int:
    import numpy as np
    from sklearn.metrics import adjusted_rand_score as ari
    linhas, obras, X = ler_rodada()
    idx = np.array([i for i, r in enumerate(linhas) if int(r["grupo"]) == grupo])
    minimo = max(10, len(idx) // 60)
    # Na segunda passada, "leaf": com "eom" o G0 saiu em 2 partes (1.750 e 44 obras), uma região densa contínua.
    Zi = latente(X[idx], SEMENTE)
    ri, pi = agrupar(Zi, minimo, "leaf")
    met = metricas(Zi, ri)
    met["ari_sementes"] = [round(ari(ri, agrupar(latente(X[idx], s), minimo, "leaf")[0]), 4) for s in SEMENTES_EXTRAS]
    met["ari_medio"] = round(sum(met["ari_sementes"]) / len(SEMENTES_EXTRAS), 4)
    sub = [obras[i] for i in idx]
    resultado = dict(data=str(date.today()), grupo=grupo, n=int(len(idx)), min_cluster_size=minimo, selecao="leaf", metricas=met,
                     grupos=resumo_grupos(sub, X[idx], ri, pi, f"G{grupo}"),
                     obras={linhas[i]["obra_id"]: int(r) for i, r in zip(idx, ri)})
    arq = RESULTADO.with_name(f"h11-refino-g{grupo}.json")
    publico = {k: v for k, v in resultado.items() if k != "obras"}
    arq.write_text(json.dumps(publico, ensure_ascii=False, indent=1), encoding="utf-8")
    (SAIDA / f"refino-g{grupo}.json").write_text(json.dumps(resultado, ensure_ascii=False), encoding="utf-8")
    print(f"G{grupo}: {len(idx)} obras, {met['grupos']} subgrupos, ruído {met['ruido']}, ARI {met['ari_sementes']}")
    print(f"gravado: {arq.relative_to(RAIZ)}")
    return 0


def remontar_mapa(site: bool = False) -> int:
    """Refaz o HTML a partir da última rodada e das segundas passadas, sem recalcular a projeção."""
    import numpy as np
    linhas, obras, X = ler_rodada()
    resultado = json.loads(RESULTADO.read_text(encoding="utf-8"))
    rot = np.array([int(r["grupo"]) for r in linhas])
    prob = np.array([float(r["prob"]) for r in linhas])
    sub = np.array([int(r["subgrupo"]) for r in linhas])
    Y = np.array([[float(r["x"]), float(r["y"])] for r in linhas])
    refinos = {}
    for arq in sorted(SAIDA.glob("refino-g*.json")):
        r = json.loads(arq.read_text(encoding="utf-8"))
        refinos[str(r["grupo"])] = r
    html = mapa(obras, rot, prob, sub, Y, grafo_knn(X), resultado, X, refinos)
    if site:
        destino = RAIZ / "site/static/espaco-latente/mapa.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(html, encoding="utf-8")
        print(f"gravado: {destino.relative_to(RAIZ)}")
    return 0


# ---------- autoteste ----------

def autoteste() -> int:
    falhas = 0

    def caso(nome, obtido, esperado=True):
        nonlocal falhas
        ok = obtido == esperado
        falhas += not ok
        print(("ok   " if ok else "FALHA") + f" {nome}" + ("" if ok else f": {obtido!r} != {esperado!r}"))

    caso("sigla casa com caixa", bool(padrao("RAISE").search("we RAISE it")), True)
    caso("sigla não casa minúscula", bool(padrao("RAISE").search("prices raise")), False)
    caso("termo casa plural e hífen", bool(padrao("knowledge graph").search("Knowledge-Graphs are")), True)
    caso("termo não casa dentro de palavra", bool(padrao("ontology").search("paleontology")), False)
    caso("tira código do arXiv", palavras_normalizadas("cs.AI | physics.data-an | Knowledge Graphs (KG) | KG", {"kg": "knowledge graph"}),
         ["knowledge graphs", "knowledge graph"])
    caso("texto B", texto_b("T", ["a", "b"], "R"), "Title: T\nKeywords: a; b\nAbstract: R")
    caso("texto B sem palavras", texto_b("T", [], "R"), "Title: T\nAbstract: R")
    dic = {"x": [("data quality", padrao("data quality"))], "y": [("provenance", padrao("provenance"))]}
    c = classificar(dict(titulo="Data quality checks", palavras=[], resumo="we track provenance"), dic)
    caso("título pesa 3 e rotula", (c["pontos"], c["rotulos"], c["predominante"]), ({"x": 3, "y": 1}, ["x"], "x"))
    c = classificar(dict(titulo="Nada", palavras=[], resumo="nada"), dic)
    caso("sem termo fica sem classificação", c["predominante"], SEM)
    base = dict(title="T", abstract="x" * 250, document_type="article", databases="openalex", query_ids="q@v1", doi="10.1/a")
    obras, saem = preparar([base, dict(base, doi="10.1/b"), dict(base, abstract="curto", doi="10.1/c"), dict(base, document_type="dataset", doi="10.1/d")])
    caso("limpeza", (len(obras), saem), (1, {"resumo-modelo repetido": 1, "sem resumo ou resumo curto": 1, "tipo que não é estudo": 1}))
    print("falhas:", falhas)
    return 1 if falhas else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--autoteste", action="store_true")
    ap.add_argument("--refinar", type=int, metavar="GRUPO", help="segunda passada só num grupo da última rodada")
    ap.add_argument("--mapa", action="store_true", help="refaz o mapa a partir da última rodada e das segundas passadas")
    ap.add_argument("--site", action="store_true", help="com --mapa, copia o mapa para site/static/espaco-latente/")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if a.autoteste:
        return autoteste()
    _runtime_do_windows()
    if a.refinar is not None:
        return refinar(a.refinar)
    if a.mapa:
        return remontar_mapa(a.site)
    return rodar()


if __name__ == "__main__":
    sys.exit(main())
