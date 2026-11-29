"""Rotina 2: registro de identificadores (definição x uso) e sequências contíguas.

Descobre por regex como cada família de ID é definida (linha de tabela cuja primeira célula é o ID, título
`### ID`, item de lista em negrito, ou nome de arquivo) em seu arquivo canônico, e depois procura os usos em todos
os documentos de conteúdo (fora de blocos de código e do front-matter).

Famílias principais (geram ERRO ou AVISO): F-nn (runbook, seção 6), S-nn (bugs suspeitos), VAL-nn (validação),
RQ-DSH-nn (requisitos de interface), M-nn (métricas e alertas), L-nn (verificações, escrito `Lnn`), REQ-FR/NFR/PRV/DQ/GOV-nnn
(registro de requisitos), RQ-CONS-nn e RQ-protótipo-nn (proposta de pesquisa; ainda podem não existir).
Demais famílias (ADR, DDR, RDR, OQ, RSK, TD, PAT, ALG, CQ, CQ-D, ACH) só geram INFO.

Regras (códigos): ID-SEM-DEFINICAO, ID-DUPLICADO, ID-SALTO, ID-ORFAO, ID-FAMILIA-AUSENTE.
Uso avulso: `python3 -I _rotinas/checar_ids.py --proximo L` imprime o próximo identificador livre da família.
"""
import dataclasses
import os
import re
import sys
import unicodedata
from typing import Dict, List, Optional, Tuple

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

NOME = "ids"
DESCRICAO = "Registro de IDs: uso sem definição, definição duplicada e saltos em sequências contíguas."

@dataclasses.dataclass
class Fam:
    nome: str
    prefixo: str  # forma do ID sem o número (para --proximo)
    rx: str  # regex do ID completo
    canon: List[str]  # arquivos canônicos (relativos à raiz da documentação); [] = qualquer arquivo
    nivel: str = "info"  # 'principal' ou 'info'
    seq: bool = False  # confere saltos
    por_arquivo: Tuple[str, ...] = ()  # pastas cujos nomes de arquivo definem o ID (ADR, DDR, RDR): uma por nível
    largura: int = 2
    hifen: bool = True  # o ID escreve "-" entre prefixo e número (L01 não)
    tipos_def: Tuple[str, ...] = ("tabela", "cabecalho", "lista")  # formas que contam como definição

FAMILIAS: List[Fam] = [
    Fam("F", "F-", r"F-\d{1,2}", ["02-projeto-fonte/configuracao/runbook.md"], "principal", True, largura=1),
    Fam("S", "S-", r"S-\d{2}", ["02-projeto-fonte/melhorias/bugs-suspeitos.md"], "principal", True),
    Fam("VAL", "VAL-", r"VAL-\d{2,3}", ["02-projeto-fonte/melhorias/validacao.md"], "principal", True),
    Fam("RQ-DSH", "RQ-DSH-", r"RQ-DSH-\d{2}", ["04-prototipo/interface/requisitos-da-interface.md"], "principal", False),
    Fam("M", "M-", r"M-\d{2}", ["02-projeto-fonte/melhorias/metricas-e-alertas-entre-rodadas.md"], "principal", False),
    Fam("L", "L", r"L\d{2}", ["_progresso/verificacoes.md"], "principal", True, hifen=False),
    Fam("REQ-FR", "REQ-FR-", r"REQ-FR-\d{3}", ["01-visao-geral/requisitos/registro.md"], "principal", True, largura=3, tipos_def=("cabecalho",)),
    Fam("REQ-NFR", "REQ-NFR-", r"REQ-NFR-\d{3}", ["01-visao-geral/requisitos/registro.md"], "principal", True, largura=3, tipos_def=("cabecalho",)),
    Fam("REQ-PRV", "REQ-PRV-", r"REQ-PRV-\d{3}", ["01-visao-geral/requisitos/registro.md"], "principal", True, largura=3, tipos_def=("cabecalho",)),
    Fam("REQ-DQ", "REQ-DQ-", r"REQ-DQ-\d{3}", ["01-visao-geral/requisitos/registro.md"], "principal", True, largura=3, tipos_def=("cabecalho",)),
    Fam("REQ-GOV", "REQ-GOV-", r"REQ-GOV-\d{3}", ["01-visao-geral/requisitos/registro.md"], "principal", True, largura=3, tipos_def=("cabecalho",)),
    Fam("RQ-CONS", "RQ-CONS-", r"RQ-CONS-\d{2,3}", ["05-pesquisa/publicacoes/03-requisitos-elicitacao.md"], "principal", True),
    Fam("RQ-protótipo", "RQ-protótipo-", r"RQ-protótipo-\d{2,3}", ["05-pesquisa/publicacoes/03-requisitos-elicitacao.md"], "principal", True),
    Fam("RQ-QUA", "RQ-QUA-", r"RQ-QUA-\d{2,3}", ["04-prototipo/prototipo-kdr/05-qualidade-e-testes.md"], "principal", True),
    # Demais famílias: só INFO
    Fam("ADR", "ADR-", r"ADR-\d{4}", [], "info", True, por_arquivo=("02-projeto-fonte/decisoes/adr", "04-prototipo/decisoes/adr"), largura=4),
    Fam("DDR", "DDR-", r"DDR-\d{4}", [], "info", True, por_arquivo=("02-projeto-fonte/decisoes/ddr", "03-dados/decisoes/ddr"), largura=4),
    Fam("RDR", "RDR-", r"RDR-\d{4}", [], "info", True, por_arquivo=("02-projeto-fonte/decisoes/rdr", "05-pesquisa/decisoes/rdr"), largura=4),
    Fam("OQ", "OQ-", r"OQ-\d{2}", ["01-visao-geral/registros/questoes-abertas.md"], "info", True),
    Fam("CFL", "CFL-", r"CFL-\d{2}", ["01-visao-geral/registros/conflitos-conceituais.md"], "info", True),
    Fam("RSK", "RSK-", r"RSK-\d{2}", ["01-visao-geral/registros/riscos.md"], "info", True),
    Fam("TD", "TD-", r"TD-\d{2}", ["02-projeto-fonte/melhorias/divida-tecnica.md"], "info", True),
    Fam("PAT", "PAT-", r"PAT-\d{2}", ["02-projeto-fonte/melhorias/padroes-de-projeto.md"], "info", True),
    Fam("ALG", "ALG-", r"ALG-\d{2}", ["05-pesquisa/atas/referencias-citadas.md", "05-pesquisa/verificacao-de-alegacoes.md"], "info", True),
    Fam("CQ", "CQ-", r"CQ-\d{2}", ["05-pesquisa/proveniencia/elicitacao/cqs-proveniencia.md"], "info", True),
    Fam("CQ-D", "CQ-D-", r"CQ-D-\d{2}", ["05-pesquisa/ontologia-e-cqs.md"], "info", True),
    Fam("ACH", "ACH-", r"ACH-\d{3,4}", [], "info", False, largura=3),
]

# --------------------------------------------------------------------------------------

def _cabecalho_tabela_primeira_celula(linha: str) -> Optional[str]:
    m = re.match(r"^\s*\|\s*(.*?)\s*\|", linha)
    if not m:
        return None
    cel = m.group(1)
    cel = re.sub(r"<a [^>]*>\s*</a>", "", cel)
    cel = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cel)
    return cel.replace("`", "").replace("*", "").strip()

def tipo_definicao(linha: str, id_: str) -> Optional[str]:
    """'tabela', 'cabecalho' ou 'lista' se a linha DEFINE o ID; None se só o usa."""
    cel = _cabecalho_tabela_primeira_celula(linha)
    if cel is not None and cel == id_:
        return "tabela"
    if re.match(r"^#{1,6}\s+[`*\[]*" + re.escape(id_) + r"(?![\w-])", linha):
        return "cabecalho"
    if re.match(r"^\s*(?:[-*]|\d+\.)\s+\*\*`?" + re.escape(id_) + r"(?![\w-])", linha):
        return "lista"
    return None

CABECALHOS_ID = {"id", "#", "n", "no", "nº", "identificador", "codigo", "cod", "item"}

def _norm_cab(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9#º]", "", s)

def numero(id_: str) -> int:
    return int(re.search(r"(\d+)$", id_).group(1))

RX_VERIF_PALAVRA = re.compile(r"\bverifica(?:ç|c)(?:ão|ões|ao|oes)\b", re.I)

def usos_L(linha: str) -> List[str]:
    """IDs `Lnn` (verificações) citados na linha, com regra conservadora.

    `Lnn` também é usado para número de linha de código ('L48-77', 'Apoiadores.py L25'). Só contam como ID de verificação:
    (a) tokens em linha que tem link para verificacoes.md; (b) a forma explícita `L-nn`; (c) tokens até 60 caracteres
    depois da palavra 'verificação/verificações' (sem link de código no meio).
    """
    res: List[str] = []
    sem_url = re.sub(r"\]\([^)]*\)", "]()", linha)  # não ler dentro de URLs
    tem_link_verif = "verificacoes.md" in linha
    tokens = list(re.finditer(r"(?<![\w/.-])L(-?)(\d{2})(?![\d\w])(?!\s*[-–]\s*L?\d)", sem_url))
    for m in tokens:
        token = f"L{m.group(2)}"
        if m.group(1) == "-" or tem_link_verif:
            res.append(token)
            continue
        ant = sem_url[max(0, m.start() - 60):m.start()]
        if RX_VERIF_PALAVRA.search(ant) and "](" not in ant.split("verifica")[-1]:
            res.append(token)
    return res

# --------------------------------------------------------------------------------------

class Registro:
    def __init__(self):
        # familia -> id -> lista de (arquivo, linha, tipo)
        self.defs: Dict[str, Dict[str, List[Tuple[str, int, str]]]] = {f.nome: {} for f in FAMILIAS}
        self.usos: Dict[str, Dict[str, List[Tuple[str, int]]]] = {f.nome: {} for f in FAMILIAS}
        self.canon_existe: Dict[str, bool] = {}
        # definições "homônimas" em arquivos não canônicos (possível colisão de prefixo)
        self.defs_outros: Dict[str, Dict[str, Tuple[str, int]]] = {f.nome: {} for f in FAMILIAS}

    def definir(self, fam: str, id_: str, arq: str, n: int, tipo: str):
        self.defs[fam].setdefault(id_, []).append((arq, n, tipo))

    def usar(self, fam: str, id_: str, arq: str, n: int):
        self.usos[fam].setdefault(id_, []).append((arq, n))

_REGISTRO_CACHE: Optional[Registro] = None

def construir_registro() -> Registro:
    """Constrói (uma vez por execução) o registro de definições e usos de todas as famílias."""
    global _REGISTRO_CACHE
    if _REGISTRO_CACHE is None:
        _REGISTRO_CACHE = _construir_registro()
    return _REGISTRO_CACHE

def _construir_registro() -> Registro:
    reg = Registro()
    for f in FAMILIAS:
        if f.canon:
            reg.canon_existe[f.nome] = any(os.path.isfile(os.path.join(c.DOCS, x)) for x in f.canon)
        elif f.por_arquivo:
            reg.canon_existe[f.nome] = any(os.path.isdir(os.path.join(c.DOCS, d)) for d in f.por_arquivo)
        else:
            reg.canon_existe[f.nome] = True
    # definição por nome de arquivo (ADR, DDR, RDR)
    for f in FAMILIAS:
        for pasta_rel in f.por_arquivo:
            pasta = os.path.join(c.DOCS, pasta_rel)
            if os.path.isdir(pasta):
                for nome in sorted(os.listdir(pasta)):
                    m = re.match(r"^(" + f.rx + r")-.*\.md$", nome)
                    if m:
                        reg.definir(f.nome, m.group(1), f"{pasta_rel}/{nome}", 1, "arquivo")
    rx_fam = [(f, re.compile(r"(?<![\w-])(" + f.rx + r")(?![\w])")) for f in FAMILIAS if f.nome != "L"]
    for md in c.listar_md("conteudo"):
        r = c.rel(md)
        cab = ""  # primeira célula do cabeçalho da tabela atual
        anterior_tabela = False
        for ln in c.linhas_md(c.ler(md)):
            if ln.codigo or ln.fm:
                anterior_tabela = False
                continue
            texto = ln.texto
            eh_linha_tabela = texto.lstrip().startswith("|")
            if eh_linha_tabela and not anterior_tabela:
                pc = _cabecalho_tabela_primeira_celula(texto) or ""
                cab = _norm_cab(pc)
            anterior_tabela = eh_linha_tabela
            if not texto.strip():
                continue
            tabela_de_ids = eh_linha_tabela and cab in CABECALHOS_ID
            for f, rx in rx_fam:
                for m in rx.finditer(texto):
                    id_ = m.group(1)
                    tipo = tipo_definicao(texto, id_)
                    if tipo == "tabela" and not tabela_de_ids:
                        tipo = None  # linha de uma tabela que não é de definições (ex.: "Regra | Por que bloqueia")
                    canonico = (r in f.canon) if f.canon else (not f.por_arquivo)
                    if tipo and m.start() <= 30 and not f.por_arquivo:
                        if canonico and tipo in f.tipos_def:
                            reg.definir(f.nome, id_, r, ln.n, tipo)
                            continue
                        if not canonico and f.canon and tipo == "tabela":
                            reg.defs_outros[f.nome].setdefault(id_, (r, ln.n))
                    reg.usar(f.nome, id_, r, ln.n)
            # família L (escrita Lnn)
            fl = next(x for x in FAMILIAS if x.nome == "L")
            cel = _cabecalho_tabela_primeira_celula(texto)
            if cel is not None and re.fullmatch(r"L\d{2}", cel) and r in fl.canon and tabela_de_ids:
                reg.definir("L", cel, r, ln.n, "tabela")
            for id_ in usos_L(texto):
                if r in fl.canon and cel == id_ and tabela_de_ids:
                    continue
                reg.usar("L", id_, r, ln.n)
    return reg

def _grupo_seq(f: Fam) -> str:
    return f.nome

def checar(ctx):
    col = c.Coletor(NOME)
    reg = construir_registro()
    for f in FAMILIAS:
        sev_forte = c.ERRO if f.nivel == "principal" else c.INFO
        sev_fraca = c.AVISO if f.nivel == "principal" else c.INFO
        defs = reg.defs[f.nome]
        usos = reg.usos[f.nome]
        if not reg.canon_existe[f.nome]:
            ref = f.canon[0] if f.canon else (f.por_arquivo[0] if f.por_arquivo else "")
            if usos:
                col.info(
                    "ID-FAMILIA-AUSENTE",
                    "",
                    0,
                    f"{f.nome}: {len(usos)} IDs citados, mas o arquivo de definição ({ref}) ainda não existe",
                )
            continue
        # uso sem definição (agrupado por arquivo do primeiro uso, para não gerar uma linha por ID)
        sem_def: Dict[str, List[Tuple[str, int, int]]] = {}
        for id_, lista in sorted(usos.items(), key=lambda kv: (numero(kv[0]), kv[0])):
            if id_ in defs or f.nome == "ACH":  # ACH: numeração por faixa em cada trilha (CONVENCOES.md, seção 6)
                continue
            arq, n = lista[0]
            sem_def.setdefault(arq, []).append((id_, n, len(lista)))
        for arq, itens in sem_def.items():
            ids_txt = ", ".join(i for i, _, _ in itens[:6]) + (f" e mais {len(itens) - 6}" if len(itens) > 6 else "")
            homonimos = [reg.defs_outros[f.nome][i] for i, _, _ in itens if i in reg.defs_outros[f.nome]]
            nota = ""
            if homonimos:
                nota = f"; há definição homônima em {homonimos[0][0]}:{homonimos[0][1]} (colisão de prefixo?)"
            onde = ", ".join(f.canon) or ", ".join(f.por_arquivo) or "nenhum arquivo"
            col.achados.append(
                c.Achado(
                    NOME,
                    sev_forte,
                    "ID-SEM-DEFINICAO",
                    arq,
                    itens[0][1],
                    f"{f.nome}: {len(itens)} ID(s) citado(s) sem definição em {onde}: {ids_txt}{nota}",
                )
            )
        # definição duplicada (a mesma forma de definição repetida), agrupada por arquivo
        dups: Dict[str, List[Tuple[str, int, str, str, int]]] = {}
        if f.nome != "ACH":  # ACH tem colisões de faixa entre trilhas por desenho (CONVENCOES.md, seção 6)
            for id_, lista in sorted(defs.items(), key=lambda kv: (numero(kv[0]), kv[0])):
                por_tipo: Dict[str, List[Tuple[str, int, str]]] = {}
                for item in lista:
                    por_tipo.setdefault(item[2], []).append(item)
                for tipo, itens in por_tipo.items():
                    if len(itens) > 1:
                        a2 = itens[1]
                        dups.setdefault(a2[0], []).append((id_, a2[1], tipo, itens[0][0], itens[0][1]))
        for arq, itens in dups.items():
            ids_txt = ", ".join(f"{i[0]} (linha {i[1]}, 1ª na linha {i[4]})" if i[3] == arq else f"{i[0]} (1ª em {i[3]}:{i[4]})" for i in itens[:5])
            col.achados.append(
                c.Achado(
                    NOME,
                    sev_forte,
                    "ID-DUPLICADO",
                    arq,
                    itens[0][1],
                    f"{f.nome}: {len(itens)} ID(s) definido(s) mais de uma vez: {ids_txt}{' ...' if len(itens) > 5 else ''}",
                )
            )
        # saltos
        if f.seq and defs:
            nums = sorted({numero(i) for i in defs})
            faltam = [n for n in range(nums[0], nums[-1] + 1) if n not in set(nums)]
            if faltam:
                def fmt(n):
                    return (f.prefixo + str(n).zfill(f.largura)) if f.hifen or True else str(n)

                lista_txt = ", ".join(fmt(n) for n in faltam[:12]) + (" ..." if len(faltam) > 12 else "")
                arq0 = list(defs.values())[0][0][0]
                col.achados.append(
                    c.Achado(
                        NOME,
                        sev_fraca if f.nivel == "principal" else c.INFO,
                        "ID-SALTO",
                        arq0,
                        0,
                        f"{f.nome}: sequência {fmt(nums[0])} a {fmt(nums[-1])} tem saltos ({len(faltam)}): {lista_txt}",
                    )
                )
        # definidos e nunca citados (só famílias principais; resumido em um achado)
        if f.nivel == "principal" and defs:
            orfaos = [i for i in defs if i not in usos]
            if orfaos and f.nome not in ("L",):
                orfaos.sort(key=lambda i: (numero(i), i))
                col.info(
                    "ID-ORFAO",
                    list(defs.values())[0][0][0],
                    0,
                    f"{f.nome}: {len(orfaos)} de {len(defs)} IDs definidos nunca são citados fora da definição ({', '.join(orfaos[:8])}{' ...' if len(orfaos) > 8 else ''})",
                )
    # famílias RQ-xxx novas (ainda sem entrada em FAMILIAS)
    conhecidas = {"DSH", "CONS", "protótipo", "QUA"}
    novas: Dict[str, Tuple[str, int]] = {}
    for md in c.listar_md("conteudo"):
        for ln in c.linhas_md(c.ler(md)):
            if ln.codigo or ln.fm:
                continue
            for m in re.finditer(r"(?<![\w-])RQ-([A-Za-z]{2,6})-\d{1,3}(?![\w])", ln.texto):
                if m.group(1) not in conhecidas:
                    novas.setdefault(m.group(1), (c.rel(md), ln.n))
    for fam_nova, (arq, n) in sorted(novas.items()):
        col.info("ID-FAMILIA-NOVA", arq, n, f"família RQ-{fam_nova}-nn não está registrada em FAMILIAS (checar_ids.py): acrescente uma entrada para checar definição e saltos")
    resumo = "; ".join(
        f"{f.nome} {len(reg.defs[f.nome])} def./{len(reg.usos[f.nome])} citados" for f in FAMILIAS if reg.canon_existe[f.nome]
    )
    col.info("RESUMO", "", 0, resumo)
    return col.achados

def proximo(familia: str) -> str:
    reg = construir_registro()
    alvo = next((f for f in FAMILIAS if f.nome.lower() == familia.lower()), None)
    if alvo is None:
        raise SystemExit(f"família desconhecida: {familia}. Opções: {', '.join(f.nome for f in FAMILIAS)}")
    nums = [numero(i) for i in reg.defs[alvo.nome]]
    prox = (max(nums) + 1) if nums else 1
    return f"{alvo.prefixo}{str(prox).zfill(alvo.largura)}"

def _extra(ap):
    ap.add_argument("--proximo", metavar="FAMILIA", help="imprime o próximo ID livre da família (L, F, S, VAL, RQ-DSH, M, REQ-FR, RQ-CONS, RQ-protótipo, ...)")

if __name__ == "__main__":
    if "--proximo" in sys.argv:
        i = sys.argv.index("--proximo")
        print(proximo(sys.argv[i + 1]))
        sys.exit(0)
    c.executar_cli(NOME, DESCRICAO, checar, extra_args=_extra)
