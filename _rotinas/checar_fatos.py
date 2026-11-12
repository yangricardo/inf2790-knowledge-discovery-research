"""Rotina 3: fatos numéricos centrais (`fatos.yaml`) x texto dos documentos x banco.

`_rotinas/fatos.yaml` lista cada número central da documentação. Formato (YAML simples, lista de itens):

    fatos:
      - nome: linhas_da_tabela           # identificador único (a-z, 0-9, _)
        valor: 12345                       # número em notação de programador: ponto decimal, sem separador de milhar
        unidade: linhas                    # texto livre (linhas, R$, %, habitantes...)
        data: 2026-11-11                   # data da medição ou leitura (AAAA-MM-DD)
        fonte: L51                         # L-nn de _progresso/verificacoes.md, ou texto livre (sistema externo, versão ...)
        consulta: "select count(*) from esquema.tabela"   # opcional; só SELECT/WITH; 1ª coluna da 1ª linha
        tolerancia: 0                      # opcional; diferença aceita na comparação com o banco
        documentos:                        # onde o fato aparece (caminhos relativos a inf2790-knowledge-discovery-research/)
          - 09-consumo/requisitos-da-interface.md
        padrao: 'tabela[^|\\n]{0,60}?(?P<v>\\d{1,3}(?:\\.\\d{3})+)\\s+linhas'   # opcional (regex Python)

O que a rotina faz:
1. Em cada documento listado procura o valor com as variações de formatação brasileira: milhar com ponto
   ("12.345"), decimal com vírgula ("45,6%"), sufixos "mil", "mi", "milhão/milhões", "bi", "bilhão/bilhões", "tri"
   ("123,45 bi" confere com 342533306914,69 porque arredonda para as casas mostradas). Ausência é ERRO.
2. Com `padrao` (o número fica no grupo `v` ou no 1º grupo), localiza a frase que cita o fato. Um documento listado que cita
   OUTRO valor é ERRO (AVISO se também traz o valor certo); um documento não listado que casa o padrão com outro valor é AVISO
   (pode ser medição antiga, descrita como tal).
3. Com `--completo` e `consulta`, reexecuta a consulta SELECT no banco pelo atalho do docker compose e compara com `valor`.

Códigos: FATO-INVALIDO, FATO-AUSENTE, FATO-DIVERGENTE, FATO-DIVERGENTE-OUTRO-DOC, FATO-FONTE, FATO-BANCO, FATO-BANCO-PULADO.
"""
import decimal
import os
import re
import subprocess
import sys
from decimal import Decimal, ROUND_HALF_UP

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402
import checar_ids as ids  # noqa: E402

NOME = "fatos"
DESCRICAO = "Números centrais de fatos.yaml nos documentos (formatos brasileiros) e, com --completo, no banco."

ARQUIVO_FATOS = os.path.join(c.AQUI, "fatos.yaml")
DC_PADRAO = "/tmp/projeto"
ESCALAS = {
    "mil": Decimal(10) ** 3,
    "mi": Decimal(10) ** 6,
    "milhão": Decimal(10) ** 6,
    "milhões": Decimal(10) ** 6,
    "bi": Decimal(10) ** 9,
    "bilhão": Decimal(10) ** 9,
    "bilhões": Decimal(10) ** 9,
    "tri": Decimal(10) ** 12,
}

# --------------------------------------------------------------------------------------
# YAML mínimo
# --------------------------------------------------------------------------------------


class ErroYaml(Exception):
    pass


def _tirar_comentario(s: str) -> str:
    saida, aspas = [], None
    for i, ch in enumerate(s):
        if aspas:
            saida.append(ch)
            if ch == aspas and (aspas == "'" or s[i - 1] != "\\"):
                aspas = None
        elif ch in "\"'":
            aspas = ch
            saida.append(ch)
        elif ch == "#" and (i == 0 or s[i - 1].isspace()):
            break
        else:
            saida.append(ch)
    return "".join(saida).rstrip()


def _escalar(v: str):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] == "'":
        return v[1:-1].replace("''", "'")
    if len(v) >= 2 and v[0] == v[-1] == '"':
        corpo = v[1:-1]
        return corpo.replace('\\"', '"').replace("\\\\", "\\")
    if v.startswith("[") and v.endswith("]"):
        return [_escalar(x) for x in v[1:-1].split(",") if x.strip()]
    return v


def parse_fatos(texto: str):
    """Lê o formato simples descrito no topo do módulo. Devolve lista de dicts (com '_linha')."""
    itens, atual, chave_lista = [], None, None
    for n, bruta in enumerate(texto.split("\n"), 1):
        linha = _tirar_comentario(bruta)
        if not linha.strip():
            continue
        indent = len(linha) - len(linha.lstrip(" "))
        corpo = linha.strip()
        if corpo in ("fatos:", "fatos: []") and indent == 0:
            continue
        m_item = re.match(r"^-\s+([\w-]+)\s*:\s*(.*)$", corpo)
        if m_item and (atual is None or indent <= atual["_indent"]):
            atual = {"_linha": n, "_indent": indent}
            itens.append(atual)
            chave_lista = None
            k, v = m_item.group(1), m_item.group(2)
            if v == "":
                atual[k] = []
                chave_lista = k
            else:
                atual[k] = _escalar(v)
            continue
        if atual is None:
            raise ErroYaml(f"linha {n}: conteúdo fora de um item de lista")
        if corpo.startswith("- "):
            if chave_lista is None:
                raise ErroYaml(f"linha {n}: item de lista sem chave")
            atual[chave_lista].append(_escalar(corpo[2:]))
            continue
        m = re.match(r"^([\w-]+)\s*:\s*(.*)$", corpo)
        if not m:
            raise ErroYaml(f"linha {n}: formato não reconhecido: {corpo[:40]}")
        k, v = m.group(1), m.group(2)
        if v == "":
            atual[k] = []
            chave_lista = k
        else:
            atual[k] = _escalar(v)
            chave_lista = None
    return itens


# --------------------------------------------------------------------------------------
# Números brasileiros
# --------------------------------------------------------------------------------------

NUM_RX = re.compile(
    r"(?<![\w.,])"
    r"(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+,\d+|\d+\.\d{1,2}(?![\d])|\d+)"
    r"(?:\s*(%|(?i:mil|mi|milhões|milhão|bi|bilhões|bilhão|tri)(?![\wÀ-ÿ])))?"
)


class Token:
    __slots__ = ("valor", "casas", "escala", "bruto", "linha")

    def __init__(self, valor, casas, escala, bruto, linha):
        self.valor, self.casas, self.escala, self.bruto, self.linha = valor, casas, escala, bruto, linha


def tokens_da_linha(texto: str, n: int):
    res = []
    for m in NUM_RX.finditer(texto):
        s = m.group(1)
        try:
            if "," in s:
                inteiro, dec = s.replace(".", "").split(",")
                valor, casas = Decimal(inteiro + "." + dec), len(dec)
            elif re.fullmatch(r"\d{1,3}(?:\.\d{3})+", s):
                valor, casas = Decimal(s.replace(".", "")), 0
            elif "." in s:
                valor, casas = Decimal(s), len(s.split(".")[1])
            else:
                valor, casas = Decimal(s), 0
        except decimal.InvalidOperation:
            continue
        suf = m.group(2)
        escala = ESCALAS.get(suf.lower(), Decimal(1)) if suf and suf != "%" else Decimal(1)
        res.append(Token(valor, casas, escala, m.group(0).strip(), n))
    return res


def casas_do_fato(fv: Decimal) -> int:
    e = fv.as_tuple().exponent
    return max(0, -e) if isinstance(e, int) else 0


def _arred(x: Decimal, casas: int) -> Decimal:
    return x.quantize(Decimal(1).scaleb(-casas), rounding=ROUND_HALF_UP)


def _digitos_significativos(x: Decimal) -> int:
    d = x.as_tuple().digits
    s = "".join(str(i) for i in d).lstrip("0")
    return len(s)


def confere(tok: Token, fv: Decimal, lenient: bool = False) -> bool:
    """O token (como escrito no documento) representa o valor do fato?

    - Token sem sufixo e com tantas casas quanto o fato (ou mais): igualdade exata.
    - Token sem sufixo, com decimais mas menos casas que o fato ("12,3%" para 18,77): igual depois de arredondar o fato.
    - Token com sufixo (mil, mi, bi...): igual depois de dividir o fato pela escala e arredondar às casas mostradas.
    Arredondamentos só valem com pelo menos 3 algarismos significativos (escala) ou 2 (sem sufixo), para "5 milhões" ou
    "60" não confirmarem 4.753.421 nem 60,4.
    """
    if tok.escala != 1:
        if _digitos_significativos(tok.valor) < 3:
            return False
        return _arred(fv / tok.escala, tok.casas) == _arred(tok.valor, tok.casas)
    if tok.casas >= casas_do_fato(fv) and tok.valor == fv:
        return True
    if tok.casas < casas_do_fato(fv) and tok.casas >= 1 and _digitos_significativos(tok.valor) >= 2 and _arred(fv, tok.casas) == tok.valor:
        return True
    if lenient and tok.casas >= 1 and _digitos_significativos(tok.valor) >= 3 and abs(fv) >= 10 ** 6:
        # "R$ 123,45 e R$ 320,29 bi": o sufixo da frase vale para os dois números
        return any(_arred(fv / esc, tok.casas) == _arred(tok.valor, tok.casas) for esc in (ESCALAS["mi"], ESCALAS["bi"], ESCALAS["tri"]))
    return False


_cache_tokens = {}


def tokens_do_doc(caminho: str):
    if caminho not in _cache_tokens:
        res = []
        for ln in c.linhas_md(c.ler(caminho)):
            if ln.fm:
                continue
            res.extend(tokens_da_linha(ln.texto, ln.n))
        _cache_tokens[caminho] = res
    return _cache_tokens[caminho]


def numero_capturado(s: str):
    ts = tokens_da_linha(s, 0)
    return ts[0] if ts else None


# --------------------------------------------------------------------------------------
# Banco (somente --completo)
# --------------------------------------------------------------------------------------

PROIBIDAS = re.compile(r"(?i)\b(insert|update|delete|drop|alter|create|truncate|grant|revoke|copy|call|do|vacuum|reindex|set|reset|lock|merge)\b")


def consulta_segura(q: str):
    q2 = q.strip().rstrip(";").strip()
    if not re.match(r"(?i)^(select|with)\b", q2):
        return False, "só consultas SELECT/WITH são executadas"
    if ";" in q2:
        return False, "mais de um comando"
    if PROIBIDAS.search(re.sub(r"'[^']*'", "''", q2)):
        return False, "contém palavra reservada de escrita"
    return True, q2


def achar_dc(ctx):
    for cand in (getattr(ctx, "dc", None), os.environ.get("KDR_DC"), DC_PADRAO):
        if cand and os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


def rodar_sql(dc: str, q: str, timeout=180):
    cmd = [
        dc, "exec", "-T", "-e", "PGOPTIONS=-c default_transaction_read_only=on -c statement_timeout=120000",
        "postgres-registros", "sh", "-c", 'psql -X -A -t -q -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "$1"', "sh", q,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip().splitlines()[-1][:160] if (r.stderr or r.stdout).strip() else f"saída {r.returncode}")
    linhas = [x for x in r.stdout.splitlines() if x.strip()]
    if not linhas:
        raise RuntimeError("a consulta não devolveu linhas")
    return linhas[0].split("|")[0].strip()


# --------------------------------------------------------------------------------------


def carregar_fatos(col):
    if not os.path.isfile(ARQUIVO_FATOS):
        col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", 0, "arquivo fatos.yaml não encontrado")
        return []
    try:
        brutos = parse_fatos(c.ler(ARQUIVO_FATOS))
    except ErroYaml as e:
        col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", 0, f"fatos.yaml mal formado: {e}")
        return []
    fatos, nomes = [], {}
    for it in brutos:
        n = it["_linha"]
        nome = it.get("nome", "")
        if not re.fullmatch(r"[a-z0-9_]+", nome or ""):
            col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", n, f"nome ausente ou inválido: '{nome}'")
            continue
        if nome in nomes:
            col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", n, f"nome '{nome}' repetido (primeiro na linha {nomes[nome]})")
            continue
        nomes[nome] = n
        try:
            it["_valor"] = Decimal(str(it.get("valor", "")))
        except decimal.InvalidOperation:
            col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", n, f"{nome}: 'valor' não é um número ({it.get('valor')!r})")
            continue
        docs = it.get("documentos") or []
        if not isinstance(docs, list) or not docs:
            col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", n, f"{nome}: lista 'documentos' ausente ou vazia")
            continue
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(it.get("data", ""))):
            col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", n, f"{nome}: 'data' ausente ou fora de AAAA-MM-DD")
            continue
        if it.get("padrao"):
            try:
                it["_rx"] = re.compile(it["padrao"])
            except re.error as e:
                col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", n, f"{nome}: 'padrao' não é regex válida ({e})")
                continue
        fatos.append(it)
    return fatos


def checar(ctx):
    col = c.Coletor(NOME)
    fatos = carregar_fatos(col)
    if not fatos:
        return col.achados
    reg = ids.construir_registro()
    L_definidos = set(reg.defs.get("L", {}))
    todos_docs = c.listar_md("conteudo")
    ok_docs = 0
    for f in fatos:
        nome, fv, n = f["nome"], f["_valor"], f["_linha"]
        rx = f.get("_rx")
        fonte = str(f.get("fonte", ""))
        for lid in re.findall(r"\bL\d{2}\b", fonte):
            if lid not in L_definidos:
                col.erro("FATO-FONTE", "_rotinas/fatos.yaml", n, f"{nome}: a fonte {lid} não existe em _progresso/verificacoes.md")
        listados = []
        for d in f["documentos"]:
            caminho = os.path.join(c.DOCS, d)
            if not os.path.isfile(caminho):
                col.erro("FATO-AUSENTE", "_rotinas/fatos.yaml", n, f"{nome}: documento listado não existe: {d}")
                continue
            listados.append(caminho)
            toks = tokens_do_doc(caminho)
            achou = [t for t in toks if confere(t, fv)]
            divergentes = []
            if rx:
                for ln in c.linhas_md(c.ler(caminho)):
                    if ln.fm:
                        continue
                    for m in rx.finditer(ln.texto):
                        txt = m.groupdict().get("v") or (m.group(1) if m.groups() else None)
                        if not txt:
                            continue
                        t = numero_capturado(txt)
                        if t is not None and not confere(t, fv, lenient=True):
                            divergentes.append((ln.n, t.bruto))
            if divergentes:
                sev = c.AVISO if achou else c.ERRO
                for ln_n, bruto in divergentes[:3]:
                    col.achados.append(
                        c.Achado(NOME, sev, "FATO-DIVERGENTE", d, ln_n, f"{nome}: o documento cita '{bruto}' e fatos.yaml diz {fv:f} ({f.get('unidade', '')})".replace(".000000", ""))
                    )
            elif not achou:
                col.erro("FATO-AUSENTE", d, 1, f"{nome}: o valor {fv:f} ({f.get('unidade', '')}) não aparece neste documento (nem em formato brasileiro)".replace(".000000", ""))
            else:
                ok_docs += 1
        # outros documentos que casam o padrão com valor diferente
        if rx:
            for md in todos_docs:
                if md in listados:
                    continue
                r = c.rel(md)
                if r.startswith("_progresso/"):
                    continue
                vistos = 0
                for ln in c.linhas_md(c.ler(md)):
                    if ln.fm or vistos >= 2:
                        continue
                    for m in rx.finditer(ln.texto):
                        txt = m.groupdict().get("v") or (m.group(1) if m.groups() else None)
                        t = numero_capturado(txt) if txt else None
                        if t is not None and not confere(t, fv, lenient=True):
                            col.achados.append(
                                c.Achado(NOME, c.AVISO, "FATO-DIVERGENTE-OUTRO-DOC", r, ln.n, f"{nome}: cita '{t.bruto}' (fatos.yaml: {fv:f}); medição antiga ou número desatualizado?".replace(".000000", ""))
                            )
                            vistos += 1
                            break
    # banco
    com_consulta = [f for f in fatos if f.get("consulta")]
    if ctx.completo and com_consulta:
        dc = achar_dc(ctx)
        if not dc:
            col.aviso("FATO-BANCO-PULADO", "_rotinas/fatos.yaml", 0, f"{len(com_consulta)} consultas puladas: atalho do docker compose não encontrado (use --dc ou KDR_DC)")
        else:
            try:
                rodar_sql(dc, "select 1")
                banco_ok = True
            except Exception as e:  # noqa: BLE001
                banco_ok = False
                col.aviso("FATO-BANCO-PULADO", "_rotinas/fatos.yaml", 0, f"{len(com_consulta)} consultas puladas: banco indisponível ({e})")
            if banco_ok:
                conferem = 0
                for f in com_consulta:
                    ok, q = consulta_segura(f["consulta"])
                    if not ok:
                        col.erro("FATO-INVALIDO", "_rotinas/fatos.yaml", f["_linha"], f"{f['nome']}: consulta recusada ({q})")
                        continue
                    try:
                        bruto = rodar_sql(dc, q)
                        obtido = Decimal(bruto)
                    except Exception as e:  # noqa: BLE001
                        col.aviso("FATO-BANCO", "_rotinas/fatos.yaml", f["_linha"], f"{f['nome']}: a consulta falhou ({e})")
                        continue
                    tol = Decimal(str(f.get("tolerancia", "0")))
                    if abs(obtido - f["_valor"]) <= tol:
                        conferem += 1
                    else:
                        col.erro("FATO-BANCO", "_rotinas/fatos.yaml", f["_linha"], f"{f['nome']}: o banco devolve {obtido} e fatos.yaml diz {f['_valor']} (tolerância {tol})")
                col.info("FATO-BANCO-RESUMO", "_rotinas/fatos.yaml", 0, f"{conferem} de {len(com_consulta)} consultas conferem com o banco")
    elif com_consulta:
        col.info("FATO-BANCO-NAO-RODADO", "_rotinas/fatos.yaml", 0, f"{len(com_consulta)} fatos têm consulta; só são reexecutadas com --completo")
    n_docs = sum(len(f["documentos"]) for f in fatos)
    col.info("RESUMO", "_rotinas/fatos.yaml", 0, f"{len(fatos)} fatos; {n_docs} pares (fato, documento); {ok_docs} conferem")
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
