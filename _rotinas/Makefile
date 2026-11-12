# Rotinas de coerência da documentação (inf2790-knowledge-discovery-research).
# Uso: `make -C _rotinas <alvo>` (ou `cd _rotinas && make <alvo>`). Sem alvo, mostra a ajuda.
# Tudo roda com `python3 -I` (modo isolado, só biblioteca padrão) e só LÊ os arquivos do projeto.

PY   ?= python3 -I
AQUI := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
ROTINAS_LISTA := links ids fatos frontmatter diagramas referencias rastreabilidade codigo_vs_docs latex privacidade

.DEFAULT_GOAL := ajuda
.PHONY: ajuda coerencia coerencia-completo rotina proximo-id $(ROTINAS_LISTA)

ajuda:
	@printf '%s\n' \
	'Rotinas de coerência da documentação' \
	'' \
	'| Alvo                    | O que faz                                                                         |' \
	'|-------------------------|-----------------------------------------------------------------------------------|' \
	'| make coerencia          | roda as 10 rotinas em modo rápido (sem banco e sem LaTeX) e grava o relatório     |' \
	'| make coerencia-completo | inclui as consultas de fatos.yaml (docker compose) e a compilação com latexmk     |' \
	'| make <rotina>           | só uma rotina, com todos os achados: links ids fatos frontmatter diagramas        |' \
	'|                         |   referencias rastreabilidade codigo_vs_docs latex privacidade                    |' \
	'| make rotina R=ids,fatos | várias rotinas (R= lista com vírgulas); aceita FLAGS=--completo                  |' \
	'| make proximo-id F=L     | próximo ID livre da família F (L, F, S, VAL, RQ-DSH, REQ-FR, RQ-CONS...)          |' \
	'| make ajuda              | esta tabela                                                                       |' \
	'' \
	'Relatório gerado: ../_progresso/coerencia-relatorio.md (código de saída 1 se houver ERRO).' \
	'Detalhes, limitações e como acrescentar uma regra: README.md desta pasta.'

coerencia:
	@$(PY) $(AQUI)coerencia.py --rapido

coerencia-completo:
	@$(PY) $(AQUI)coerencia.py --completo

$(ROTINAS_LISTA):
	@$(PY) $(AQUI)coerencia.py --so $@ --tudo $(FLAGS)

rotina:
	@test -n "$(R)" || { echo "uso: make rotina R=links,ids [FLAGS=--completo]"; exit 2; }
	@$(PY) $(AQUI)coerencia.py --so $(R) --tudo $(FLAGS)

proximo-id:
	@test -n "$(F)" || { echo "uso: make proximo-id F=L"; exit 2; }
	@$(PY) $(AQUI)checar_ids.py --proximo $(F)
