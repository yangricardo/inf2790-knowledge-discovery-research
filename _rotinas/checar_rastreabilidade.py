"""Rotina 7: rastreabilidade dos requisitos (critério de aceitação, teste e origem).

Famílias cobertas: `RQ-DSH-nn` (interface), `RQ-CONS-nn` e `RQ-protótipo-nn` (proposta de pesquisa), `RQ-QUA-nn` (qualidade)
e `REQ-FR/NFR/PRV/DQ/GOV-nnn` (registro de requisitos). Tolera que RQ-CONS, RQ-protótipo e RQ-QUA ainda não existam.

Regras:
- RQ-*: cada linha de tabela com ID precisa de critério de aceitação (ERRO se vazio), origem (ERRO se a coluna existe
  e está vazia) e teste (AVISO). Colunas que a tabela não tem geram uma única INFO por arquivo.
- Origens que citam requisito, regra ou questão inexistente (RQ-*, REQ-*, VAL-*): ERRO. Aceita listas abreviadas
  ("REQ-PRV-001, 005, 007" e "RQ-DSH-01 a 08").
- REQ-*: cada seção `### REQ-...` tem "Critério de aceitação" (ERRO se vazio; AVISO se não traz verificação), "Fonte"
  ou "Origem (candidatos)" (ERRO se ambos vazios) e "Rastreia para" (AVISO); toda REQ listada na tabela-resumo tem seção;
  toda REQ do registro aparece na matriz de rastreabilidade e vice-versa.
- Testes: `def test_*` em código de exemplo da proposta devem estar na coluna Teste de algum requisito ou citar um ID
  de requisito; testes citados na coluna Teste como existentes e ausentes no código viram AVISO ("a criar" vira INFO).
- Matriz resumida por origem (abreviações `CONS-nn`, `protótipo-nn`): cada número precisa existir.
"""
import os
import re
import sys
import unicodedata
from typing import Dict, List, Set, Tuple

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402
import checar_ids as ids  # noqa: E402

NOME = "rastreabilidade"
DESCRICAO = "Requisitos RQ-* e REQ-*: critério de aceitação, teste e origem; referências a requisito inexistente."

RQ_RX = re.compile(r"^(RQ-(?:DSH|CONS|protótipo|QUA))-(\d+)$")
VAZIO = re.compile(r"^\s*(-|—|–|n/?a|a definir|tbd|\?)?\s*$", re.I)
REF_PREFIXOS = r"(REQ-(?:FR|NFR|PRV|DQ|GOV)-|RQ-(?:DSH|CONS|protótipo|QUA)-|VAL-)"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9 #]", " ", s).strip()


def celulas(linha: str) -> List[str]:
    t = linha.strip()
    if t.startswith("|"):
        t = t[1:]
    if t.endswith("|"):
        t = t[:-1]
    return [x.strip() for x in re.split(r"(?<!\\)\|", t)]


def limpar_id(cel: str) -> str:
    cel = re.sub(r"<a [^>]*>\s*</a>", "", cel)
    cel = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cel)
    return cel.replace("`", "").replace("*", "").strip()


def tabelas(caminho: str):
    """Gera (cabecalho_normalizado, [(n, celulas)]) para cada tabela Markdown do arquivo."""
    atual_cab, atual_rows, anterior = None, [], False
    for ln in c.linhas_md(c.ler(caminho)):
        eh = (not ln.codigo) and (not ln.fm) and ln.texto.lstrip().startswith("|")
        if eh:
            cels = celulas(ln.texto)
            if not anterior:
                if atual_cab is not None:
                    yield atual_cab, atual_rows
                atual_cab, atual_rows = [norm(x) for x in cels], []
            elif not all(re.fullmatch(r":?-{2,}:?", x or "--") for x in cels if x != ""):
                atual_rows.append((ln.n, cels))
        else:
            if anterior and atual_cab is not None:
                yield atual_cab, atual_rows
                atual_cab, atual_rows = None, []
        anterior = eh
    if atual_cab is not None:
        yield atual_cab, atual_rows


def indice_coluna(cab: List[str], *chaves: str):
    for i, h in enumerate(cab):
        for k in chaves:
            if h.startswith(k) or k in h.split():
                return i
    return None


def expandir_ids(texto: str) -> Set[str]:
    """IDs de requisito/regra citados num trecho, com listas abreviadas ("REQ-PRV-001, 005 e 007"; "RQ-DSH-01 a 08")."""
    res: Set[str] = set()
    rx = re.compile(REF_PREFIXOS + r"(\d+)")
    pos = 0
    while True:
        m = rx.search(texto, pos)
        if not m:
            break
        prefixo, n1 = m.group(1), m.group(2)
        largura = len(n1)
        res.add(prefixo + n1)
        fim = m.end()
        ultimo = int(n1)
        while True:
            m2 = re.compile(r"\s*(,|\be\b|\ba\b|;)\s*(?:" + re.escape(prefixo) + r")?(\d{2,3})(?!\d)").match(texto, fim)
            if not m2:
                break
            n2 = int(m2.group(2))
            if m2.group(1) == "a" and n2 >= ultimo:
                for k in range(ultimo + 1, n2 + 1):
                    res.add(prefixo + str(k).zfill(largura))
            else:
                res.add(prefixo + str(n2).zfill(largura))
            ultimo = n2
            fim = m2.end()
        pos = fim
    return res


def checar(ctx):
    col = c.Coletor(NOME)
    reg = ids.construir_registro()
    definidos: Set[str] = set()
    for fam in ("RQ-DSH", "RQ-CONS", "RQ-protótipo", "RQ-QUA", "REQ-FR", "REQ-NFR", "REQ-PRV", "REQ-DQ", "REQ-GOV", "VAL"):
        definidos |= set(reg.defs.get(fam, {}))
    docs = c.listar_md("conteudo")

    # ---------- RQ-*: tabelas com ID ----------
    rq_linhas: Dict[str, Tuple[str, int]] = {}
    sem_coluna: Dict[Tuple[str, str, str], int] = {}
    teste_citados: Dict[str, Tuple[str, int, bool]] = {}  # nome do teste -> (arquivo, linha, a_criar)
    for md in docs:
        r = c.rel(md)
        for cab, rows in tabelas(md):
            if not cab or cab[0] not in ids.CABECALHOS_ID:
                continue
            i_crit = indice_coluna(cab, "criterio", "metrica")
            i_teste = indice_coluna(cab, "teste", "nivel de teste", "verificacao")
            i_orig = indice_coluna(cab, "origem", "fonte")
            i_prio = indice_coluna(cab, "prio", "prioridade")
            for n, cels in rows:
                if not cels:
                    continue
                idc = limpar_id(cels[0])
                m = RQ_RX.match(idc)
                if not m:
                    continue
                fam = m.group(1)
                rq_linhas[idc] = (r, n)
                def cel(i):
                    return cels[i] if i is not None and i < len(cels) else None

                prio_txt = norm(cel(i_prio) or "")
                fora_de_escopo = prio_txt in ("fora", "won t", "wont", "nao agora", "adiado")
                for rotulo, i, sev, codigo in (
                    ("critério de aceitação", i_crit, c.ERRO, "RQ-SEM-CRITERIO"),
                    ("teste", i_teste, c.AVISO, "RQ-SEM-TESTE"),
                    ("origem", i_orig, c.ERRO, "RQ-SEM-ORIGEM"),
                    ("prioridade", i_prio, c.AVISO, "RQ-SEM-PRIORIDADE"),
                ):
                    valor = cel(i)
                    if i is None:
                        sem_coluna.setdefault((r, fam, rotulo), n)
                    elif valor is None or VAZIO.match(valor):
                        if fora_de_escopo:  # item adiado/fora do escopo do protótipo: a lacuna é esperada
                            col.achados.append(c.Achado(NOME, c.INFO, codigo, r, n, f"{idc} (fora do escopo) sem {rotulo}"))
                        else:
                            col.achados.append(c.Achado(NOME, sev, codigo, r, n, f"{idc} sem {rotulo}"))
                # referências na origem (e na linha toda) que não existem
                orig = cel(i_orig) or ""
                for ref in sorted(expandir_ids(orig)):
                    if ref not in definidos and ref != idc:
                        fam_ref = re.match(REF_PREFIXOS, ref).group(1).rstrip("-")
                        existe_arq = reg.canon_existe.get(fam_ref, True)
                        sev = c.ERRO if existe_arq else c.INFO
                        col.achados.append(c.Achado(NOME, sev, "RQ-ORIGEM-INEXISTENTE", r, n, f"{idc}: a origem cita {ref}, que não está definido"))
                # testes citados na coluna Teste
                t = cel(i_teste) or ""
                for nome in re.findall(r"`(test_\w+)`", t):
                    teste_citados[nome] = (r, n, "a criar" in t.lower())
    for (r, fam, rotulo), n in sorted(sem_coluna.items()):
        col.info("RQ-SEM-COLUNA", r, n, f"a tabela de {fam} não tem coluna de {rotulo}; a verificação não se aplica (ver o documento)")

    # ---------- REQ-*: seções do registro ----------
    registro = os.path.join(c.DOCS, "01-visao-geral/requisitos", "registro.md")
    secoes = {}
    resumo_tabela = {}
    if os.path.isfile(registro):
        rr = c.rel(registro)
        linhas = c.linhas_md(c.ler(registro))
        atual = None
        for ln in linhas:
            if ln.codigo or ln.fm:
                continue
            m = re.match(r"^###\s+(REQ-(?:FR|NFR|PRV|DQ|GOV)-\d{3})\b", ln.texto)
            if m:
                atual = m.group(1)
                secoes[atual] = {"linha": ln.n, "campos": {}}
                continue
            if re.match(r"^#{1,3}\s", ln.texto):
                atual = None
            if atual and ln.texto.lstrip().startswith("|"):
                cels = celulas(ln.texto)
                if len(cels) >= 2:
                    secoes[atual]["campos"][norm(cels[0])] = cels[1]
            else:
                m2 = re.match(r"^\|\s*(REQ-(?:FR|NFR|PRV|DQ|GOV)-\d{3})\s*\|", ln.texto)
                if m2:
                    resumo_tabela.setdefault(m2.group(1), ln.n)
        for req, s in sorted(secoes.items()):
            campos = s["campos"]
            crit = campos.get("criterio de aceitacao", "")
            if VAZIO.match(crit):
                col.erro("REQ-SEM-CRITERIO", rr, s["linha"], f"{req} sem critério de aceitação")
            elif not re.search(r"(?i)verifica[cç][aã]o|select |\bsql\b|comando|`[^`]+`", crit):
                col.aviso("REQ-CRITERIO-SEM-VERIFICACAO", rr, s["linha"], f"{req}: o critério de aceitação não traz consulta, comando ou verificação")
            fonte = campos.get("fonte", "")
            origem = campos.get("origem candidatos", "")
            if VAZIO.match(fonte) and VAZIO.match(origem):
                col.erro("REQ-SEM-ORIGEM", rr, s["linha"], f"{req} sem Fonte nem Origem (candidatos)")
            if VAZIO.match(campos.get("rastreia para", "")):
                col.aviso("REQ-SEM-RASTREIO", rr, s["linha"], f"{req} sem 'Rastreia para'")
        for req, n in sorted(resumo_tabela.items()):
            if req not in secoes:
                col.aviso("REQ-SEM-SECAO", rr, n, f"{req} está na tabela-resumo e não tem seção '### {req}'")
        # matriz de rastreabilidade
        matriz = os.path.join(c.DOCS, "01-visao-geral/requisitos", "matriz-rastreabilidade.md")
        if os.path.isfile(matriz):
            rm = c.rel(matriz)
            na_matriz = {}
            for cab, rows in tabelas(matriz):
                if cab and cab[0] == "requisito":
                    for n, cels in rows:
                        mm = re.match(r"^(REQ-(?:FR|NFR|PRV|DQ|GOV)-\d{3})\b", limpar_id(cels[0]) if cels else "")
                        if mm:
                            na_matriz[mm.group(1)] = n
            for req in sorted(secoes):
                if req not in na_matriz:
                    col.aviso("REQ-FORA-DA-MATRIZ", rm, 1, f"{req} está no registro e não na matriz de rastreabilidade")
            for req, n in sorted(na_matriz.items()):
                if req not in secoes:
                    col.erro("MATRIZ-REQ-INEXISTENTE", rm, n, f"a matriz cita {req}, que não existe no registro")
    else:
        col.info("REGISTRO-AUSENTE", "01-visao-geral/requisitos/registro.md", 0, "registro de requisitos não encontrado")

    # ---------- matriz resumida por origem (CONS-nn, protótipo-nn) ----------
    doc_req = os.path.join(c.DOCS, "05-pesquisa", "publicacoes", "03-requisitos-elicitacao.md")
    if os.path.isfile(doc_req) and (reg.defs.get("RQ-CONS") or reg.defs.get("RQ-protótipo")):
        rd = c.rel(doc_req)
        for cab, rows in tabelas(doc_req):
            if cab and cab[0] == "origem" and len(cab) == 2:
                for n, cels in rows:
                    if len(cels) < 2:
                        continue
                    for parte in cels[1].split(";"):
                        parte = re.sub(r"\([^)]*\)", "", parte)
                        mp = re.match(r"\s*(CONS|protótipo)-", parte)
                        if not mp:
                            continue
                        familia = "RQ-" + mp.group(1)
                        definidos_fam = set(reg.defs.get(familia, {}))
                        larg = max((len(i.rsplit("-", 1)[1]) for i in definidos_fam), default=2)
                        trecho = re.sub(r"^\s*(CONS|protótipo)-", "", parte)
                        nums = []
                        for tok in re.finditer(r"(\d+)(?:\s*a\s*(\d+))?", trecho):
                            a = int(tok.group(1))
                            b = int(tok.group(2) or a)
                            nums += list(range(a, b + 1))
                        for k in nums:
                            ident = f"{familia}-{str(k).zfill(larg)}"
                            if ident not in definidos_fam:
                                col.erro("MATRIZ-RQ-INEXISTENTE", rd, n, f"a matriz por origem cita {ident}, que não está definido")

    # ---------- testes x requisitos ----------
    testes_codigo: Dict[str, Tuple[str, int, bool]] = {}
    for p in c.listar_arquivos((".py",), "conteudo"):
        r = c.rel(p)
        if "fontes-abertas" in r.split("/") or not ("/publicacoes/" in "/" + r or "/prototipo-kdr/" in "/" + r):
            continue
        if not re.search(r"(^|/)(test_\w+\.py|tests/)", r):
            continue
        texto = c.ler(p)
        linhas = texto.split("\n")
        for i, ln in enumerate(linhas):
            m = re.match(r"^\s*(?:async\s+)?def\s+(test_\w+)", ln)
            if m:
                corpo = "\n".join(linhas[i:i + 15])
                cita = bool(re.search(REF_PREFIXOS + r"\d+", corpo))
                testes_codigo[m.group(1)] = (r, i + 1, cita)
    if testes_codigo or teste_citados:
        sem_req: Dict[str, List[Tuple[str, int]]] = {}
        for nome, (r, n, cita) in sorted(testes_codigo.items()):
            if nome not in teste_citados and not cita:
                sem_req.setdefault(r, []).append((nome, n))
        for r, itens in sem_req.items():
            col.aviso(
                "TESTE-SEM-REQUISITO",
                r,
                itens[0][1],
                f"{len(itens)} teste(s) sem requisito (nem na coluna Teste de um requisito, nem citando um ID): "
                + ", ".join(i[0] for i in itens[:4])
                + (" ..." if len(itens) > 4 else ""),
            )
        for nome, (r, n, a_criar) in sorted(teste_citados.items()):
            if nome not in testes_codigo:
                if a_criar:
                    col.info("TESTE-A-CRIAR", r, n, f"{nome} é citado como 'a criar' e ainda não existe no código")
                elif testes_codigo:
                    col.aviso("TESTE-CITADO-AUSENTE", r, n, f"{nome} é citado na coluna Teste, mas não existe no código de exemplo")
    ausentes = [f for f in ("RQ-CONS", "RQ-protótipo", "RQ-QUA") if not reg.defs.get(f)]
    if ausentes:
        col.info("FAMILIA-AINDA-NAO-EXISTE", "", 0, f"ainda sem requisitos definidos: {', '.join(ausentes)}")
    col.info(
        "RESUMO",
        "",
        0,
        f"{len(rq_linhas)} requisitos RQ-* em tabelas; {len(secoes)} seções REQ-*; {len(testes_codigo)} testes no código de exemplo; {len(teste_citados)} testes citados em tabelas",
    )
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
