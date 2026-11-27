"""Rotina 10: segredos e dados pessoais nos documentos (CONVENCOES.md, seção 7).

Procura, em .md, .puml, .iuml, .bib, .tex, .sql, .py, .yaml, .sh e similares da documentação (exceto `atas/`, fonte
imutável, e as cópias de terceiros em `fontes-abertas/`). Nos textos extraídos de PDF (`referencias-md/`, publicados no
site) vale um conjunto menor, para evitar falso positivo em artigos: segredos, CPF e dados de protocolo de assinatura
eletrônica (assinante, código de verificação, endereço IP rotulado, geolocalização).
- atribuição de valor a chaves secretas (`fernet_key`, `secret_key`, `password`, `token`...), strings de conexão com
  senha, tokens de serviços conhecidos (Slack, canal, AWS, GitHub, JWT) e blocos de chave privada;
- `ticket=` e endereços de relatório de terceiros com a chave em `?r=` (copiada por engano);
- CPF e CNPJ formatados ou isolados perto da palavra "cpf"/"cnpj"; e-mails reais;
- nomes depois de um título de tratamento (Prof., Dr.);
- sequências longas de hexadecimal ou base64 (AVISO).

REGRA FIRME: esta rotina NUNCA imprime o valor encontrado. O achado mostra só o caminho, a linha e o TIPO.
"""
import os
import re
import sys

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

NOME = "privacidade"
DESCRICAO = "Segredos e dados pessoais (CPF/CNPJ, e-mail, tokens, ticket, ?r= de relatório, nomes depois de título)."

SUFIXOS = (".md", ".puml", ".iuml", ".bib", ".tex", ".sql", ".py", ".yaml", ".yml", ".sh", ".txt", ".csv", ".json", ".toml", ".cfg", ".env")
ALLOW_HEX: set = set()  # resumos de arquivos públicos, em minúsculas, que não devem ser acusados

# (regex, tipo, severidade)
SEGREDOS = [
    (re.compile(r"postgres(?:ql)?://[^\s:/@<]+:[^\s@/<>*]{3,}@"), "string de conexão com senha", c.ERRO),
    (
        re.compile(
            r"(?i)\b(fernet_key|secret_key|jwt_secret|internal_api_secret_key|api_secret|api_key|apikey|access_key|client_secret|password|passwd|senha|token)\b[\"']?\s*[:=]\s*[\"']?([A-Za-z0-9_\-+/=.]{12,})"
        ),
        "possível valor de segredo atribuído a uma chave",
        c.ERRO,
    ),
    (re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}"), "token do Slack", c.ERRO),
    (re.compile(r"\b[MN][A-Za-z\d]{23,}\.[\w-]{6}\.[\w-]{27,}\b"), "token do canal", c.ERRO),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "chave de acesso da AWS", c.ERRO),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b"), "token do GitHub", c.ERRO),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"), "chave de API (formato sk-)", c.ERRO),
    (re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"), "chave de API do Google", c.ERRO),
    (re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"), "JWT", c.ERRO),
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY"), "bloco de chave privada", c.ERRO),
    (re.compile(r"(?i)ticket\s*="), "parâmetro ticket", c.ERRO),
    (re.compile(r"(?i)app\.painel\.com/view\?[^\s)>\"']*\br=[A-Za-z0-9_%=.-]{20,}"), "chave ?r= de relatório de terceiros", c.ERRO),
    (re.compile(r"(?i)\b(?:https?://)[^\s/@:]+:[^\s/@]{3,}@[^\s/]+"), "URL com usuário e senha", c.ERRO),
]
# CPF / CNPJ / e-mail
PII = [
    (re.compile(r"(?<!\d)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)"), "CPF formatado", c.ERRO),
    (re.compile(r"(?<!\d)\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}(?!\d)"), "CNPJ formatado", c.AVISO),
    (re.compile(r"(?i)\b(?:cpf|cnpj)\b[^|\n]{0,30}?(?<!\d)(\d{11}|\d{14})(?!\d)"), "CPF/CNPJ só com dígitos perto da palavra cpf/cnpj", c.AVISO),
    (re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"), "endereço de e-mail", c.AVISO),
]
# nomes de pessoas
NOMES = [
    (
        re.compile(r"\b(?:Prof\.|Profa\.|Dr\.|Dra\.|Sr\.|Sra\.)\s+(?:[A-ZÁÂÃÀÉÊÍÓÔÕÚÇ][a-záâãàéêíóôõúç]+(?:\s+(?:de|da|do|dos|das|e))?\s+){1,3}[A-ZÁÂÃÀÉÊÍÓÔÕÚÇ][a-záâãàéêíóôõúç]+"),
        "nome depois de título de tratamento",
        c.AVISO,
    ),
]
# dados de protocolo de assinatura eletrônica (só nos textos extraídos de PDF, onde essas páginas costumam vir junto)
ASSINATURA = [
    (re.compile(r"(?i)assinad[oa] (?:eletronicamente|digitalmente) por\s+\S"), "nome de quem assinou (protocolo de assinatura)", c.AVISO),
    # exige ao menos uma letra A-F: o identificador de pesquisador (ORCID) tem o mesmo formato, só com dígitos
    (re.compile(r"\b(?=[0-9-]*[A-F])[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}\b"), "código de verificação de assinatura", c.AVISO),
    (re.compile(r"(?i)\b(?:endere[cç]o )?IP\b\s*[:=]?\s*(?:\d{1,3}\.){3}\d{1,3}\b"), "endereço IP rotulado", c.AVISO),
    (re.compile(r"(?i)geolocaliza[cç][aã]o\s*[:=]|latitude\s*[:=]\s*-?\d{1,2}\.\d{3,}"), "geolocalização", c.AVISO),
]
PII_NOS_EXTRAIDOS = {"CPF formatado", "CPF/CNPJ só com dígitos perto da palavra cpf/cnpj"}
# contexto que torna o achado inofensivo (marcadores de exemplo e mascaramento)
SINTETICO = re.compile(r"(?<!\d)(?:0*12345678\d*|00123456\d+|1{11,14}|0{11,14}|9{11,14})(?!\d)")  # dígitos de exemplo (só vale para CPF/CNPJ)
PLACEHOLDER = re.compile(r"(?i)(mascarad|<defina>|<segredo>|<[A-Za-z_ -]{2,30}>|exemplo|fict|sint[ée]tic|\*\*\*|xxxx|changeme|\$\{|\bfoo\b|\bbar\b|example\.|noreply|seu_|sua_|your_)")
EMAIL_PERMITIDO = re.compile(r"(?i)(noreply|no-reply|example\.|exemplo|@users\.noreply|@anthropic\.com)")


def _arquivos():
    vistos = []
    for p in c.listar_arquivos(SUFIXOS, "todos"):
        r = c.rel(p)
        partes = r.split("/")
        if "fontes-abertas" in partes or partes[0] in ("atas", "assets", "diagramas") and r.endswith((".svg",)):
            continue
        if r in c.EXCLUIR_ARQUIVOS or os.path.getsize(p) > 5_000_000:
            continue
        if r == "_rotinas/checar_privacidade.py":
            continue  # contém os padrões de busca como texto
        vistos.append(p)
    return vistos


def checar(ctx):
    col = c.Coletor(NOME)
    arquivos = _arquivos()
    for p in arquivos:
        r = c.rel(p)
        eh_md = p.endswith(".md")
        extraido = "referencias-md" in r.split("/")  # texto extraído de PDF: conjunto menor de regras
        linhas = c.linhas_md(c.ler(p)) if eh_md else None
        if linhas is None:
            linhas = [c.Linha(i + 1, ln, False, False) for i, ln in enumerate(c.ler(p).split("\n"))]
        for ln in linhas:
            t = ln.texto
            if not t.strip():
                continue
            marcador = bool(PLACEHOLDER.search(t))
            # segredos
            for rx, tipo, sev in SEGREDOS:
                if rx.search(t):
                    if tipo.startswith("possível valor") and marcador:
                        continue
                    if "string de conexão" in tipo and marcador:
                        continue
                    if "URL com usuário" in tipo and marcador:
                        continue
                    col.achados.append(c.Achado(NOME, sev, "PRIV-SEGREDO", r, ln.n, f"{tipo} (valor omitido)"))
            # dados pessoais
            for rx, tipo, sev in PII:
                if extraido and tipo not in PII_NOS_EXTRAIDOS:
                    continue
                for m in rx.finditer(t):
                    if tipo == "endereço de e-mail" and EMAIL_PERMITIDO.search(t):
                        continue
                    if (marcador or SINTETICO.search(m.group(0))) and tipo != "endereço de e-mail":
                        continue
                    if tipo == "endereço de e-mail" and marcador:
                        continue
                    col.achados.append(c.Achado(NOME, sev, "PRIV-PESSOAL", r, ln.n, f"{tipo} (valor omitido)"))
                    break
            if extraido:  # nos textos extraídos não valem as regras de nomes e de sequências longas
                for rx, tipo, sev in ASSINATURA:
                    if rx.search(t):
                        col.achados.append(c.Achado(NOME, sev, "PRIV-ASSINATURA", r, ln.n, f"{tipo} (valor omitido)"))
                continue
            # nomes
            for rx, tipo, sev in NOMES:
                for m in rx.finditer(t):
                    if marcador:
                        continue
                    col.achados.append(c.Achado(NOME, sev, "PRIV-NOME", r, ln.n, f"{tipo} (nome omitido)"))
                    break
            # sequências longas
            for tok in re.findall(r"\b[0-9a-fA-F]{33,}\b", t):
                # 40 (git/SHA-1), 64 (SHA-256) e 128 (SHA-512) hex são, em regra, resumos de arquivo ou commit, não segredos
                if len(tok) in (40, 64, 128) or tok.lower() in ALLOW_HEX or re.search(r"(?i)sha|hash|commit|md5|checksum|digest", t):
                    continue
                col.achados.append(c.Achado(NOME, c.AVISO, "PRIV-HEX", r, ln.n, "sequência hexadecimal longa fora de contexto de hash (valor omitido)"))
            for tok in re.findall(r"[A-Za-z0-9+/=_-]{60,}", t):
                if tok.count("/") >= 2 or tok.lower() in ALLOW_HEX or re.fullmatch(r"[0-9a-fA-F]+", tok):
                    continue
                if not (re.search(r"[A-Z]", tok) and re.search(r"[a-z]", tok) and re.search(r"\d", tok)):
                    continue  # caminho, URL ou nome com hífens: base64 de verdade mistura maiúsculas, minúsculas e dígitos
                if sum(1 for ch in re.split(r"[-_./]", tok) if re.fullmatch(r"[A-Za-z]{3,}", ch)) >= 2:
                    continue  # nome de arquivo ou âncora feito de palavras separadas por hífen
                if re.search(r"(?i)sha|hash|base64|image|data:|\.png|\.svg|\.pdf", t):
                    continue
                col.achados.append(c.Achado(NOME, c.AVISO, "PRIV-BASE64", r, ln.n, "sequência longa tipo base64 (valor omitido)"))
    col.info("RESUMO", "", 0, f"{len(arquivos)} arquivos varridos; os valores encontrados nunca são impressos")
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
