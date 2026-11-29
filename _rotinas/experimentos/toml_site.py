#!/usr/bin/env python3
"""Hipótese 1, critério 3: a página gerada a partir do TOML compila, e um JSON corrompido derruba a compilação?

Trabalha numa cópia descartável do repositório (o site publicado não muda): gera o JSON e uma página a partir de
`_rotinas/experimentos/toml/casos/regra/vocabulario.toml`, liga o validador ao `prebuild`, acrescenta TOML ao realce
de sintaxe, compila, e compila de novo com o JSON quebrado de dois jeitos. Grava
`05-pesquisa/experimentos/resultados/01-toml-site.json`. Precisa de rede (`npm ci` na cópia) e leva alguns minutos.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/toml_site.py
"""
import datetime
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
TOML = RAIZ / "_rotinas/experimentos/toml/casos/regra/vocabulario.toml"
SAIDA = RAIZ / "05-pesquisa/experimentos/resultados/01-toml-site.json"
REALCE = "additionalLanguages: ['bash', 'sql', 'python', 'yaml', 'json']"


def rodar(*cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def copiar_repositorio(destino: Path) -> None:
    """Clona o último commit e traz as mudanças ainda não commitadas."""
    subprocess.run(["git", "clone", "-q", "--no-hardlinks", str(RAIZ), str(destino)], check=True)
    for cmd in (["git", "diff", "--name-only", "HEAD"], ["git", "ls-files", "--others", "--exclude-standard"]):
        for rel in rodar(*cmd, cwd=RAIZ).stdout.splitlines():
            origem = RAIZ / rel
            if origem.is_file():
                (destino / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(origem, destino / rel)


def trocar(arquivo: Path, antigo: str, novo: str) -> None:
    texto = arquivo.read_text(encoding="utf-8")
    if texto.count(antigo) != 1:
        raise SystemExit(f"{arquivo.name}: trecho esperado não encontrado: {antigo}")
    arquivo.write_text(texto.replace(antigo, novo), encoding="utf-8")


def pagina(vocab: dict, fonte: str) -> str:
    linhas = ["---", 'title: "Vocabulário de ensaio"', "---", "", "# Vocabulário de ensaio", "",
              "| Termo | Em inglês | Sinônimos | Estado |", "|---|---|---|---|"]
    for t in vocab["termo"]:
        linhas.append(f"| {t['pt']} | {t['en']} | {', '.join(t['sinonimos']) or 'nenhum'} | {t['estado']} |")
    return "\n".join(linhas) + "\n\n## Arquivo\n\n```toml\n" + fonte + "```\n"


def mensagem(r) -> str:
    achadas = [l.strip() for l in (r.stdout + r.stderr).splitlines() if "vocabulário" in l or l.strip().startswith("✖")]
    return " | ".join(achadas[:4])


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="ensaio-toml-") as tmp:
        copia = Path(tmp) / "repo"
        copiar_repositorio(copia)
        site = copia / "site"
        with TOML.open("rb") as f:
            vocab = tomllib.load(f)
        dados = site / "src/dados-experimento/vocabulario.json"
        dados.parent.mkdir(parents=True, exist_ok=True)
        bom = json.dumps(vocab, ensure_ascii=False, indent=1) + "\n"
        dados.write_text(bom, encoding="utf-8")
        (copia / "05-pesquisa/experimentos/vocabulario-ensaio.md").write_text(
            pagina(vocab, TOML.read_text(encoding="utf-8")), encoding="utf-8")
        trocar(site / "docusaurus.config.ts", REALCE, REALCE[:-1] + ", 'toml']")
        trocar(site / "package.json", '"prebuild": "',
               '"prebuild": "node scripts/experimentos/vocabulario-validar.mts src/dados-experimento/vocabulario.json && ')
        r = rodar("npm", "ci", "--no-audit", "--no-fund", cwd=site)
        if r.returncode:
            raise SystemExit("npm ci falhou:\n" + r.stderr[-2000:])

        inteiro = rodar("npm", "run", "build", cwd=site)
        html = site / "build/05-pesquisa/experimentos/vocabulario-ensaio/index.html"
        texto = html.read_text(encoding="utf-8") if html.exists() else ""
        com_pagina = {
            "build": inteiro.returncode,
            "validador": mensagem(inteiro),
            "avisos": (inteiro.stdout + inteiro.stderr).count("[WARNING]"),
            "pagina_existe": html.exists(),
            "linhas_da_tabela": len(re.findall(r"<tr", texto)),
            "bloco_toml": "language-toml" in texto,
            "tokens_de_tabela_toml": len(re.findall(r'class="token table class-name"', texto)),
            "tokens_de_chave_toml": len(re.findall(r'class="token key property"', texto)),
        }
        corrompidos = {}
        torto = json.loads(bom)
        torto["termo"][0]["estado"] = "talvez"
        for nome, conteudo in (("json_cortado", bom[: len(bom) // 2]),
                               ("fora_do_esquema", json.dumps(torto, ensure_ascii=False))):
            dados.write_text(conteudo, encoding="utf-8")
            r = rodar("npm", "run", "build", cwd=site)
            corrompidos[nome] = {"build": r.returncode, "mensagem": mensagem(r)}
    atende = (com_pagina["build"] == 0 and com_pagina["pagina_existe"] and all(c["build"] != 0 for c in corrompidos.values()))
    resultado = {"hipotese": 1, "data": datetime.date.today().isoformat(),
                 "criterios": {"3_pagina_compila_e_json_corrompido_derruba": atende},
                 "pagina": com_pagina, "corrompidos": corrompidos}
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
