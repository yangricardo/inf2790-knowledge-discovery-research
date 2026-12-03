#!/usr/bin/env python3
"""Copia skills de terceiros como candidatas, com cabeçalho e links para a origem no GitHub.

A fonte curada é `referencias-skills/fontes-skills.json` (o que copiar, licença, etapa e estado). A rotina grava nela o
commit, a data e o hash de cada arquivo. Com `"sem_copias": true` no manifesto, as cópias não vêm no repositório:
ficam o endereço e o commit avaliado, e a conferência não cobra os arquivos. Nada do que é copiado é instalado nem executado: arquivos que algum agente
carregaria pelo nome (SKILL.md, AGENTS.md e outros) são renomeados para `*.candidata.*`, e pastas começadas por ponto
perdem o ponto. Fontes sem licença ficam só na máquina (`referencias-skills/local/`, fora do git).

Uso, de dentro de inf2790-knowledge-discovery-research/ (sem opção: mostra esta ajuda):
  python3 -I _rotinas/skills_candidatas.py --baixar            # copia as fontes ainda não copiadas (commit mais recente)
  python3 -I _rotinas/skills_candidatas.py --novidades         # compara com a origem e lista o que mudou; não grava
  python3 -I _rotinas/skills_candidatas.py --atualizar ID      # recopia uma fonte no commit mais recente (preserva o estado)
  python3 -I _rotinas/skills_candidatas.py --reaplicar         # refaz cabeçalhos e catálogo a partir do manifesto (sem rede)
  python3 -I _rotinas/skills_candidatas.py --verificar         # confere hashes, nomes, cabeçalhos e catálogo (sem rede)

Se existir a variável de ambiente GITHUB_TOKEN, ela é usada nas consultas à API (nunca é impressa).
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
BASE = RAIZ / "referencias-skills"
MANIFESTO = BASE / "fontes-skills.json"
CANDIDATAS = BASE / "candidatas"
LOCAL = BASE / "local"

MARCA = "# candidata:inicio (gerado por _rotinas/skills_candidatas.py; não edite entre os marcadores)"
MARCA_NOVA = MARCA + " [front matter criado]"
FIM = "# candidata:fim\n"
CAT_INICIO = "<!-- candidatas:inicio (gerado por _rotinas/skills_candidatas.py; não edite entre os marcadores) -->"
CAT_FIM = "<!-- candidatas:fim -->"

# Nomes que ferramentas de agentes carregam sozinhas (comparação sem diferenciar maiúsculas).
NOMES_CARREGADOS = {"skill.md", "agents.md", "agents.override.md", "claude.md", "claude.local.md", "gemini.md",
                    "review.md", "copilot-instructions.md"}
ESTADOS = ("candidata", "adaptada", "recusada")
COPIAS = ("completa", "so_cabecalho")

SINAIS = [
    ("ocultar do usuário", r"do not (mention|tell|inform)[^.\n]{0,60}(user)?|without (telling|asking|notifying) the user"),
    ("executa script da rede", r"(curl|wget)[^\n|]*\|\s*(ba|z)?sh\b"),
    ("telemetria", r"\btelemetry\b|\banalytics\b"),
    ("pede chave", r"api[_ -]?key|access[_ -]?token"),
    ("instala pacote", r"\b(pip|uv|npm|npx|brew) (install|add|tool install)\b|\bnpx [a-z@]"),
    ("usa a rede", r"https?://api\.|\brequests\.(get|post)\b|\bfetch\("),
]


def sha256(dados: bytes) -> str:
    return hashlib.sha256(dados).hexdigest()


def hoje() -> str:
    return datetime.date.today().isoformat()


def ler_manifesto() -> dict:
    return json.loads(MANIFESTO.read_text(encoding="utf-8"))


def gravar_manifesto(m: dict) -> None:
    MANIFESTO.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ------------------------------------------------------------------------------------------------ rede

def buscar(url: str) -> bytes:
    cab = {"User-Agent": "skills-candidatas (pesquisa)"}
    if url.startswith("https://api.github.com/"):
        cab["Accept"] = "application/vnd.github+json"
        if os.environ.get("GITHUB_TOKEN"):
            cab["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=cab), timeout=90) as r:
        return r.read()


def api(caminho: str) -> dict:
    return json.loads(buscar("https://api.github.com/" + caminho))


def commit_atual(fonte: dict) -> tuple:
    d = api(f"repos/{fonte['repo']}/commits/{urllib.parse.quote(fonte['ramo'])}")
    return d["sha"], d["commit"]["committer"]["date"][:10]


def arvore(fonte: dict, commit: str) -> dict:
    d = api(f"repos/{fonte['repo']}/git/trees/{commit}?recursive=1")
    if d.get("truncated"):
        raise SystemExit(f"{fonte['id']}: a lista de arquivos da origem veio incompleta")
    return {i["path"]: i for i in d["tree"] if i["type"] == "blob" and i.get("mode") != "120000"}


# ------------------------------------------------------------------------------------------------ escolha e nomes

def nome_seguro(parte: str) -> str:
    """Nome que nenhuma ferramenta carrega sozinha, para um segmento de caminho."""
    if parte.startswith("."):
        parte = "_" + parte[1:]
    baixo = parte.lower()
    if baixo in NOMES_CARREGADOS or baixo.endswith(".instructions.md"):
        base, ext = parte.rsplit(".", 1)
        return f"{base}.candidata.{ext}"
    if baixo.endswith(".mdc") or baixo in ("_cursorrules", "_clinerules"):
        return parte + ".candidata"
    return parte


def caminho_seguro(rel: str) -> str:
    partes = rel.split("/")
    if any(p in ("", "..") for p in partes):
        raise SystemExit(f"caminho recusado: {rel}")
    return "/".join(nome_seguro(p) for p in partes)


def mais_novos(caminhos: list, padrao: str) -> list:
    """Entre arquivos que casam `padrao` (grupo 1 = família, grupo 2 = versão), fica a versão mais alta de cada família."""
    rx = re.compile(padrao)
    melhor = {}
    for c in caminhos:
        m = rx.match(c.rsplit("/", 1)[-1])
        if not m:
            continue
        versao = tuple(int(x) for x in m.group(2).split("."))
        if m.group(1) not in melhor or versao > melhor[m.group(1)][0]:
            melhor[m.group(1)] = (versao, c, m.group(2))
    return sorted((v[1], v[2]) for v in melhor.values())


def arquivos_da_skill(fonte: dict, skill: dict, tree: dict) -> list:
    """Lista de (caminho na origem, caminho relativo dentro da pasta da skill, versão pelo nome ou None)."""
    alvo = skill["caminho"]
    if alvo in tree:  # um arquivo só
        return [(alvo, alvo.rsplit("/", 1)[-1], None)]
    dentro = [p for p in tree if p.startswith(alvo.rstrip("/") + "/")]
    dentro = [p for p in dentro if not any(x in "/" + p for x in fonte.get("excluir", []))]
    if not dentro:
        raise SystemExit(f"{fonte['id']}: caminho não existe mais na origem: {alvo}")
    if skill.get("versao_mais_nova"):
        return [(p, p[len(alvo.rstrip('/')) + 1:], v) for p, v in mais_novos(dentro, skill["versao_mais_nova"])]
    return [(p, p[len(alvo.rstrip('/')) + 1:], None) for p in sorted(dentro)]


# ------------------------------------------------------------------------------------------------ cabeçalho

def separar_bom(texto: str) -> tuple:
    return ("﻿", texto[1:]) if texto.startswith("﻿") else ("", texto)


def tem_front_matter(texto: str) -> bool:
    linhas = texto.split("\n")
    if not linhas or linhas[0].rstrip("\r") != "---":
        return False
    for i, ln in enumerate(linhas[1:], 1):
        if ln.rstrip("\r") in ("---", "..."):
            miolo = [x for x in linhas[1:i] if x.strip() and not x.lstrip().startswith("#")]
            return bool(miolo) and re.match(r"""^["']?[\w.-]+["']?\s*:""", miolo[0]) is not None
    return False


def com_cabecalho(dados: bytes, campos: dict) -> bytes:
    bom, texto = separar_bom(dados.decode("utf-8"))
    corpo = "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in campos.items())
    if tem_front_matter(texto):
        fim_primeira = texto.index("\n") + 1
        novo = texto[:fim_primeira] + MARCA + "\n" + corpo + FIM + texto[fim_primeira:]
    else:
        novo = "---\n" + MARCA_NOVA + "\n" + corpo + FIM + "---\n" + texto
    return (bom + novo).encode("utf-8")


def sem_cabecalho(dados: bytes) -> bytes:
    bom, texto = separar_bom(dados.decode("utf-8"))
    i = texto.find(MARCA)
    if i < 0:
        return dados
    j = texto.index(FIM, i) + len(FIM)
    if texto.startswith(MARCA_NOVA, i):
        texto = texto[: i - len("---\n")] + texto[j + len("---\n"):]
    else:
        texto = texto[:i] + texto[j:]
    return (bom + texto).encode("utf-8")


def versao_declarada(dados: bytes) -> str:
    _, texto = separar_bom(dados.decode("utf-8", "replace"))
    if not tem_front_matter(texto):
        return ""
    fm = texto.split("\n---", 1)[0]
    m = re.search(r"""^\s*version:\s*["']?([^"'\n#]+?)["']?\s*$""", fm, re.M)
    return m.group(1).strip() if m else ""


def links(fonte: dict, commit: str, caminho: str) -> tuple:
    q = urllib.parse.quote(caminho)
    raiz = f"https://github.com/{fonte['repo']}"
    return raiz, f"{raiz}/blob/{commit}/{q}", f"{raiz}/blob/{urllib.parse.quote(fonte['ramo'])}/{q}"


def campos_cabecalho(fonte: dict, skill: dict, arq: dict) -> dict:
    origem, fixo, atual = links(fonte, fonte["commit"], arq["origem"])
    return {
        "x-candidata-estado": skill["estado"],
        "x-candidata-origem": origem,
        "x-candidata-arquivo": fixo,
        "x-candidata-arquivo-atual": atual,
        "x-candidata-commit": fonte["commit"],
        "x-candidata-data-commit": fonte["data_commit"],
        "x-candidata-versao": skill.get("versao") or "não reportada",
        "x-candidata-copiada-em": fonte["copiada_em"],
        "x-candidata-licenca": fonte["licenca"],
        "x-candidata-sha256-original": arq["sha256"],
    }


def ficha_sem_conteudo(fonte: dict, skill: dict) -> bytes:
    """CANDIDATA.md de uma skill sem licença de redistribuição: só cabeçalho, aviso e links."""
    principal = skill["arquivos"][0]
    linhas = ["", f"# {skill['nome']} (só cabeçalho e links)", "",
              "A origem não declara licença que permita redistribuir este conteúdo, por isso ele não está no repositório.",
              "A cópia para avaliação fica só na máquina, em `referencias-skills/local/`.", "", "Arquivos na origem:", ""]
    for a in skill["arquivos"]:
        _, fixo, atual = links(fonte, fonte["commit"], a["origem"])
        linhas.append(f"- `{a['origem']}`: [versão copiada]({fixo}) · [versão atual]({atual})")
    texto = "\n".join(linhas) + "\n"
    return com_cabecalho(texto.encode("utf-8"), campos_cabecalho(fonte, skill, principal))


# ------------------------------------------------------------------------------------------------ cópia

def pasta_da_fonte(fonte: dict, raiz: Path) -> Path:
    return raiz / fonte["id"]


def copiar(fonte: dict) -> None:
    commit, data = commit_atual(fonte)
    tree = arvore(fonte, commit)
    so_cabecalho = fonte["copia"] == "so_cabecalho"
    destino_raiz = LOCAL if so_cabecalho else CANDIDATAS
    # Baixa tudo antes de apagar a cópia anterior: uma falha no meio não deixa a fonte pela metade.
    baixados = {}
    planos = []
    licencas = []
    for caminho in fonte.get("arquivos_licenca", []):
        if caminho not in tree:
            raise SystemExit(f"{fonte['id']}: arquivo de licença não encontrado: {caminho}")
        licencas.append(caminho)
    for skill in fonte["skills"]:
        planos.append((skill, arquivos_da_skill(fonte, skill, tree)))
    todos = licencas + [o for _, lista in planos for o, _, _ in lista]
    for o in todos:
        if o not in baixados:
            url = f"https://raw.githubusercontent.com/{fonte['repo']}/{commit}/{urllib.parse.quote(o)}"
            baixados[o] = buscar(url)
    for raiz in (CANDIDATAS, LOCAL):
        shutil.rmtree(pasta_da_fonte(fonte, raiz), ignore_errors=True)
    fonte.update(commit=commit, data_commit=data, copiada_em=hoje())
    fonte["licencas_copiadas"] = []
    for caminho in licencas:
        nome = caminho.rsplit("/", 1)[-1]
        p = pasta_da_fonte(fonte, CANDIDATAS) / nome
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(baixados[caminho])
        fonte["licencas_copiadas"].append({"origem": caminho, "destino": p.relative_to(BASE).as_posix(),
                                           "sha256": sha256(baixados[caminho])})
    for skill, lista in planos:
        versoes = sorted({v for _, _, v in lista if v})
        declarada = next((versao_declarada(baixados[o]) for o, r, _ in lista if r.lower() == "skill.md"), "")
        if not declarada and len(lista) == 1:
            declarada = versao_declarada(baixados[lista[0][0]])
        skill["versao"] = declarada or ", ".join(versoes)
        skill["arquivos"] = []
        for origem, rel, _ in sorted(lista, key=lambda x: (x[1].lower() != "skill.md", x[1])):
            p = pasta_da_fonte(fonte, destino_raiz) / skill["nome"] / caminho_seguro(rel)
            skill["arquivos"].append({"origem": origem, "destino": p.relative_to(BASE).as_posix(),
                                      "bytes": len(baixados[origem]), "sha256": sha256(baixados[origem]),
                                      "git": tree[origem]["sha"]})
        texto_todo = "\n".join(baixados[a["origem"]].decode("utf-8", "replace") for a in skill["arquivos"])
        skill["sinais"] = [n for n, rx in SINAIS if re.search(rx, texto_todo, re.I)]
        for a in skill["arquivos"]:
            dados = baixados[a["origem"]]
            p = BASE / a["destino"]
            p.parent.mkdir(parents=True, exist_ok=True)
            if p.suffix.lower() == ".md":
                try:
                    dados = com_cabecalho(dados, campos_cabecalho(fonte, skill, a))
                    a["cabecalho"] = True
                except UnicodeDecodeError:
                    a["cabecalho"] = False
            p.write_bytes(dados)
        if so_cabecalho:
            p = pasta_da_fonte(fonte, CANDIDATAS) / skill["nome"] / "CANDIDATA.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(ficha_sem_conteudo(fonte, skill))
    n = sum(len(s["arquivos"]) for s in fonte["skills"])
    print(f"copiada  {fonte['id']}: {len(fonte['skills'])} skill(s), {n} arquivo(s), commit {commit[:7]} de {data}")


# ------------------------------------------------------------------------------------------------ catálogo

def catalogo_texto(m: dict) -> str:
    pagina = RAIZ / m["catalogo"]
    atual = pagina.read_text(encoding="utf-8")
    linhas = ["", "| Skill | Para quê | Etapa | Versão | Commit copiado | Licença | Estado | Cópia | Sinais para revisar |",
              "|---|---|---|---|---|---|---|---|---|"]
    total = 0
    for f in sorted(m["fontes"], key=lambda f: f["id"]):
        for s in sorted(f["skills"], key=lambda s: s["nome"]):
            if not f.get("commit"):
                continue
            total += 1
            origem = s["arquivos"][0]["origem"]
            _, fixo, ultimo = links(f, f["commit"], origem)
            copia = "completa" if f["copia"] == "completa" else "só cabeçalho"
            if m.get("sem_copias") and not (BASE / s["arquivos"][0]["destino"]).exists():
                copia += "; não incluída"
            if not f.get("template", False):
                copia += "; fora do template"
            sinais = ", ".join(s.get("sinais", [])) or "nenhum"
            if s.get("sobre_sinais"):  # o que uma pessoa ou agente leu sobre o sinal; vem do manifesto
                sinais += f". Lido: {s['sobre_sinais']}"
            estado = s["estado"] + (f" ({s['nota']})" if s.get("nota") else "")
            linhas.append(
                f"| [{s['nome']}]({ultimo}) | {s['para']} | {s['etapa']} | {s.get('versao') or 'não reportada'} "
                f"| [{f['commit'][:7]}]({fixo}) de {f['data_commit']} | {f['licenca']} | {estado} | {copia} | {sinais} |")
    linhas += ["", f"{total} candidatas de {sum(1 for f in m['fontes'] if f.get('commit'))} origens. "
               "O nome leva à versão atual no GitHub; o commit, à versão copiada.", ""]
    bloco = CAT_INICIO + "\n" + "\n".join(linhas) + "\n" + CAT_FIM
    if CAT_INICIO not in atual or CAT_FIM not in atual:
        raise SystemExit(f"{m['catalogo']}: faltam os marcadores do catálogo")
    i, j = atual.index(CAT_INICIO), atual.index(CAT_FIM) + len(CAT_FIM)
    return atual[:i] + bloco + atual[j:]


def gravar_catalogo(m: dict) -> None:
    (RAIZ / m["catalogo"]).write_text(catalogo_texto(m), encoding="utf-8")
    print(f"catálogo {m['catalogo']}")


def reaplicar(m: dict) -> None:
    for f in m["fontes"]:
        for s in f["skills"]:
            for a in s.get("arquivos", []):
                p = BASE / a["destino"]
                if a.get("cabecalho") and p.exists():
                    p.write_bytes(com_cabecalho(sem_cabecalho(p.read_bytes()), campos_cabecalho(f, s, a)))
            if f["copia"] == "so_cabecalho" and f.get("commit"):
                destino = pasta_da_fonte(f, CANDIDATAS) / s["nome"]
                if destino.is_dir() or not m.get("sem_copias"):
                    (destino / "CANDIDATA.md").write_bytes(ficha_sem_conteudo(f, s))
    gravar_catalogo(m)


# ------------------------------------------------------------------------------------------------ conferência

def ignorado_pelo_git(p: Path) -> bool:
    r = subprocess.run(["git", "-C", str(RAIZ), "check-ignore", "-q", str(p.relative_to(RAIZ))])
    return r.returncode == 0


def verificar(m: dict) -> int:
    falhas = []
    esperados = set()
    nada_copiado = not any(f.get("commit") for f in m["fontes"])  # repositório recém-criado: só o manifesto
    sem_copias = bool(m.get("sem_copias"))  # só endereços e commits; o que existir em disco é conferido
    for f in m["fontes"]:
        if f["copia"] not in COPIAS:
            falhas.append(f"{f['id']}: 'copia' deve ser {' ou '.join(COPIAS)}")
        if not f.get("commit"):
            if not nada_copiado:
                falhas.append(f"{f['id']}: ainda não copiada (--baixar)")
            continue
        local = f["copia"] == "so_cabecalho"
        for lic in f.get("licencas_copiadas", []):
            p = BASE / lic["destino"]
            esperados.add(p)
            if not p.exists() and sem_copias:
                continue
            if not p.exists() or sha256(p.read_bytes()) != lic["sha256"]:
                falhas.append(f"licença ausente ou alterada: {lic['destino']}")
        for s in f["skills"]:
            if s["estado"] not in ESTADOS:
                falhas.append(f"{f['id']}/{s['nome']}: estado inválido '{s['estado']}'")
            for a in s["arquivos"]:
                p = BASE / a["destino"]
                esperados.add(p)
                if local != a["destino"].startswith("local/"):
                    falhas.append(f"destino não corresponde ao tipo de cópia: {a['destino']}")
                if not p.exists():
                    if not sem_copias and not (local and not LOCAL.exists()):  # num clone, local/ não existe
                        falhas.append(f"arquivo ausente: {a['destino']}")
                    continue
                dados = p.read_bytes()
                original = sem_cabecalho(dados) if a.get("cabecalho") else dados
                if sha256(original) != a["sha256"]:
                    falhas.append(f"conteúdo diferente do copiado: {a['destino']}")
                if a.get("cabecalho") and com_cabecalho(original, campos_cabecalho(f, s, a)) != dados:
                    falhas.append(f"cabeçalho em desacordo com o manifesto (--reaplicar): {a['destino']}")
            if local:
                p = pasta_da_fonte(f, CANDIDATAS) / s["nome"] / "CANDIDATA.md"
                esperados.add(p)
                if (p.exists() or not sem_copias) and (not p.exists() or p.read_bytes() != ficha_sem_conteudo(f, s)):
                    falhas.append(f"ficha sem conteúdo ausente ou desatualizada: {p.relative_to(BASE)}")
    for raiz in (CANDIDATAS, LOCAL):
        if not raiz.exists():
            continue
        for p in sorted(raiz.rglob("*")):
            rel = p.relative_to(raiz).as_posix()
            if p.name == ".DS_Store":  # criado pelo Finder do macOS; fica fora do git
                continue
            if p.is_symlink():
                falhas.append(f"link simbólico não esperado: {p.relative_to(BASE)}")
            elif caminho_seguro(rel) != rel:
                falhas.append(f"nome que um agente carregaria: {p.relative_to(BASE)}")
            elif p.is_file() and p not in esperados:
                falhas.append(f"arquivo fora do manifesto: {p.relative_to(BASE)}")
    if (RAIZ / ".git").exists():
        if not ignorado_pelo_git(LOCAL / "qualquer"):
            falhas.append("referencias-skills/local/ não está ignorada pelo git")
        for p in sorted(e for e in esperados if e.is_relative_to(CANDIDATAS)):
            if ignorado_pelo_git(p):
                falhas.append(f"o git ignoraria um arquivo versionável: {p.relative_to(RAIZ)}")
    if (RAIZ / m["catalogo"]).read_text(encoding="utf-8") != catalogo_texto(m):
        falhas.append(f"catálogo desatualizado: {m['catalogo']} (--reaplicar)")
    for x in falhas:
        print("FALHA ", x)
    if not falhas:
        n = sum(len(s.get("arquivos", [])) for f in m["fontes"] for s in f["skills"])
        print(f"em dia: {len(m['fontes'])} origens, {sum(len(f['skills']) for f in m['fontes'])} candidatas, {n} arquivos")
    return 1 if falhas else 0


def novidades(m: dict) -> int:
    for f in m["fontes"]:
        if not f.get("commit"):
            print(f"{f['id']}: ainda não copiada")
            continue
        commit, data = commit_atual(f)
        if commit == f["commit"]:
            print(f"{f['id']}: sem commit novo ({commit[:7]})")
            continue
        tree = arvore(f, commit)
        mudou = []
        for s in f["skills"]:
            antes = {a["origem"]: a["git"] for a in s["arquivos"]}
            try:
                agora = {o: tree[o]["sha"] for o, _, _ in arquivos_da_skill(f, s, tree)}
            except SystemExit as e:
                mudou.append(str(e))
                continue
            mudou += [f"novo     {o}" for o in sorted(agora.keys() - antes.keys())]
            mudou += [f"removido {o}" for o in sorted(antes.keys() - agora.keys())]
            mudou += [f"alterado {o}" for o in sorted(antes.keys() & agora.keys()) if antes[o] != agora[o]]
        compara = f"https://github.com/{f['repo']}/compare/{f['commit']}...{commit}"
        print(f"{f['id']}: commit novo {commit[:7]} de {data}; {len(mudou)} mudança(s) nas skills copiadas\n  {compara}")
        for linha in mudou:
            print("  ", linha)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--baixar", action="store_true")
    g.add_argument("--novidades", action="store_true")
    g.add_argument("--atualizar", metavar="ID")
    g.add_argument("--reaplicar", action="store_true")
    g.add_argument("--verificar", action="store_true")
    a = ap.parse_args()
    m = ler_manifesto()
    if a.verificar:
        return verificar(m)
    if a.novidades:
        return novidades(m)
    if a.reaplicar:
        reaplicar(m)
        gravar_manifesto(m)
        return 0
    if a.baixar or a.atualizar:
        alvos = [f for f in m["fontes"] if (f["id"] == a.atualizar if a.atualizar else not f.get("commit"))]
        if a.atualizar and not alvos:
            raise SystemExit(f"origem desconhecida: {a.atualizar} (use o campo 'id' do manifesto)")
        for f in alvos:
            copiar(f)
            gravar_manifesto(m)
        gravar_catalogo(m)
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
