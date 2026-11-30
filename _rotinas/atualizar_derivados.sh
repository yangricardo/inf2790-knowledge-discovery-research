#!/bin/sh
# Recalcula (ou, com --verificar, só confere) tudo o que é gerado a partir dos estudos e dos documentos:
#   indice.json, README de referencias-md/, blocos das fichas, mapa de estudos e página de itens fora do escopo (indexar_estudos.py);
#   PROVENIENCIA.md, os links de origem dos arquivos baixados (gerar_proveniencia.py);
#   cabeçalhos OKF (gerar_cabecalhos.py); sumário do Home.md (atualizar_home.py); catálogo das skills candidatas
#   (skills_candidatas.py); índice dos recursos de IA (indexar_recursos_ia.py); índice de termos do vocabulário
#   (indexar_termos.py); cópia dos índices para o site.
# Também confere o padrão para agentes (checar_agentes.py) e que não sobrou marca de merge.
# Não faz commit nem `git add`: mostra o que mudou e o autor decide.
# Pede Python 3.11 ou mais no `python3` do PATH; o que instalar está em AMBIENTE.md.
# Uso (de qualquer pasta):
#   sh _rotinas/atualizar_derivados.sh               # recalcula tudo, na ordem certa, e roda a rotina de coerência `estudos`
#   sh _rotinas/atualizar_derivados.sh --verificar   # só confere; sai com 1 se algo estiver fora de dia
#   sh _rotinas/atualizar_derivados.sh --verificar --rapido   # sem os cabeçalhos OKF (que consultam o histórico do git); é o que o hook usa
#   sh _rotinas/atualizar_derivados.sh --verificar --ci       # como --verificar, sem o que precisa dos PDFs locais (que não estão no git)
# Em --verificar, fora do --rapido, avisa no fim se há arquivos sem commit (sem mudar o código de saída): as checagens leem o disco.
cd "$(dirname "$0")/.." || exit 2

MODO=executar
RAPIDO=0
CI=0
for a in "$@"; do
  case "$a" in
    --verificar) MODO=verificar ;;
    --rapido) RAPIDO=1 ;;
    --ci) CI=1 ;;
    -h|--help) sed -n 2,16p "$0"; exit 0 ;;
    *) echo "opção desconhecida: $a" >&2; exit 2 ;;
  esac
done

# As rotinas leem TOML com o `tomllib`, do Python 3.11. Num Python anterior, a falta dele sairia como "fora de dia".
if ! python3 -I -c 'import sys; sys.exit(sys.version_info < (3, 11))' >/dev/null 2>&1; then
  if command -v python3 >/dev/null 2>&1; then
    achado="$(python3 -V 2>&1) em $(command -v python3)"
  else
    achado="nenhum python3 no PATH"
  fi
  echo "É preciso Python 3.11 ou mais; aqui há $achado." >&2
  echo "Nada foi conferido nem recalculado. Veja AMBIENTE.md (o que instalar e o PATH)." >&2
  exit 2
fi

PY="python3 -I"
TMP="${TMPDIR:-/tmp}/derivados.$$"
FALHAS=0

passo() {
  desc=$1
  shift
  if "$@" >"$TMP" 2>&1; then
    echo "ok     $desc"
  else
    echo "FALHA  $desc"
    tail -6 "$TMP" | sed 's/^/       /'
    FALHAS=$((FALHAS + 1))
  fi
}

# Um bloco gerado se recalcula e passa nas checagens mesmo com um conflito de merge sobrando no texto à mão.
sem_marcas_de_merge() {
  git grep --untracked -nIE '^(<<<<<<<|\|\|\|\|\|\|\||>>>>>>>)( |$)' -- . ':!referencias-skills'
  [ $? -eq 1 ] # 1: nada encontrado; 0: há marcas; outro: o git falhou
}

# As checagens leem o disco: um arquivo sem commit pode fazê-las passar aqui e falhar depois do envio, que não o leva.
# Não é falha (o hook, no --rapido, roda justamente antes de um commit): só um aviso no fim da conferência.
avisar_sem_commit() {
  pendentes=$(git -c core.quotepath=off status --porcelain --untracked-files=all 2>/dev/null)
  [ -n "$pendentes" ] || return 0
  total=$(printf '%s\n' "$pendentes" | wc -l | tr -d ' ')
  echo
  echo "ATENÇÃO  $total arquivo(s) sem commit. O resultado acima vale para o disco, não para um envio que os deixe de fora:"
  printf '%s\n' "$pendentes" | head -10 | sed 's/^/         /'
  [ "$total" -le 10 ] || echo "         ... e mais $((total - 10)) (veja git status)"
}

passo "nenhuma marca de merge esquecida" sem_marcas_de_merge

if [ "$MODO" = verificar ]; then
  passo "índice dos estudos, README, fichas, mapa e itens fora do escopo" $PY _rotinas/indexar_estudos.py --verificar
  passo "página de proveniência dos arquivos baixados" $PY _rotinas/gerar_proveniencia.py --verificar
  [ "$RAPIDO" = 0 ] && passo "cabeçalhos OKF" $PY _rotinas/gerar_cabecalhos.py --verificar
  passo "sumário do Home.md" $PY _rotinas/atualizar_home.py --verificar
  passo "índice de termos: vocabulário, estudos e páginas" $PY _rotinas/indexar_termos.py --verificar
  passo "skills candidatas: cópias, cabeçalhos e catálogo" $PY _rotinas/skills_candidatas.py --verificar
  passo "índice de recursos de IA" $PY _rotinas/indexar_recursos_ia.py --verificar
  passo "padrão para agentes, skills e links" $PY _rotinas/checar_agentes.py
  passo "candidatos de fontes, termos e questões" $PY _rotinas/candidatos.py
  passo "fórmulas de busca e página de consultas" $PY _rotinas/formulas.py --verificar
  [ "$CI" = 0 ] && passo "PDFs locais conferem com fontes.json" $PY _rotinas/fontes_pdf.py --verificar
  passo "rotina de coerência: estudos" $PY _rotinas/coerencia.py --so estudos
else
  passo "índice dos estudos, README, fichas, mapa e itens fora do escopo" $PY _rotinas/indexar_estudos.py
  passo "página de proveniência dos arquivos baixados" $PY _rotinas/gerar_proveniencia.py
  passo "catálogo das skills candidatas (sem rede)" $PY _rotinas/skills_candidatas.py --reaplicar
  passo "índice de recursos de IA" $PY _rotinas/indexar_recursos_ia.py
  passo "padrão para agentes, skills e links" $PY _rotinas/checar_agentes.py
  passo "candidatos de fontes, termos e questões" $PY _rotinas/candidatos.py
  passo "fórmulas de busca e página de consultas" $PY _rotinas/formulas.py --gerar
  passo "cabeçalhos OKF" $PY _rotinas/gerar_cabecalhos.py --executar
  passo "sumário do Home.md" $PY _rotinas/atualizar_home.py
  passo "índice de termos: vocabulário, estudos e páginas" $PY _rotinas/indexar_termos.py
  if command -v node >/dev/null 2>&1; then
    passo "índices copiados para o site (site/static/estudos/)" node site/scripts/copiar-indices.mts
  fi
  passo "rotina de coerência: estudos, fichas e referências" $PY _rotinas/coerencia.py --so estudos,fichas,referencias
  echo
  git status --short 2>/dev/null | head -20
fi

rm -f "$TMP"
SAIDA=0
if [ "$FALHAS" -gt 0 ]; then
  echo
  if [ "$MODO" = verificar ]; then
    echo "Há $FALHAS verificação(ões) fora de dia. Para recalcular: sh _rotinas/atualizar_derivados.sh"
  else
    echo "$FALHAS passo(s) falharam; veja as mensagens acima."
  fi
  SAIDA=1
fi
if [ "$MODO" = verificar ] && [ "$RAPIDO" = 0 ]; then
  avisar_sem_commit
fi
exit "$SAIDA"
