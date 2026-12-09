"""Gera as tabelas do artigo v2 a partir do JSON do formulário Research KB Lab.

Fonte: ../formulario-research-kb-lab.json (a versão do repositório, sem integrantes). Saída: um .tex por tabela em
artigo-outlook-v2/sections/gerado/. Assim o PDF e o formulário dizem a mesma coisa.

Nunca lê os integrantes do grupo nem o e-mail do professor. Só cita chaves que existem no refs.bib do artigo.

    python3 -I gerar_formulario.py              grava os arquivos
    python3 -I gerar_formulario.py --verificar  só confere; sai com 1 se algum arquivo divergir
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENTRADA = AQUI.parent / 'formulario-research-kb-lab.json'
ARTIGO = AQUI / 'artigo-outlook-v2'
SAIDA = ARTIGO / 'sections' / 'gerado'
CABECALHO = '% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.\n'

PASSOS_ZOTERO = ['Buscar publicações', 'Importar referências', 'Verificar metadados', 'Obter textos completos',
                 'Organizar coleções', 'Aplicar tags', 'Anotar trechos relevantes', 'Registrar notas analíticas',
                 'Exportar dados bibliográficos', 'Alimentar a base de conhecimento']
ELEMENTOS_BASE = ['Documentos-fonte', 'Metadados bibliográficos', 'Trechos extraídos', 'Conceitos', 'Entidades', 'Afirmações',
                  'Relações', 'Evidências', 'Atribuição de fonte', 'Perguntas de pesquisa', 'Resumos analíticos',
                  'Contradições', 'Questões não resolvidas']
ETAPAS_ARQ = [('input', 'Fontes de entrada'), ('ingest', 'Ingestão'), ('parse', 'Extração de texto'), ('chunk', 'Segmentação'),
              ('meta', 'Metadados'), ('embed', 'Representações vetoriais'), ('index', 'Indexação'), ('retrieve', 'Recuperação'),
              ('extract', 'Extração de conhecimento'), ('graph', 'Construção de grafo'), ('validate', 'Validação'),
              ('output', 'Geração de saídas')]
MATURIDADE = ['Perguntas de pesquisa explícitas', 'Escopo delimitado', 'Corpus documentado', 'Cada referência rastreável',
              'Documentos organizados', 'Conceitos extraídos de forma sistemática', 'Relações com tipo e justificativa',
              'Afirmações com página ou trecho', 'Achados conflitantes identificados', 'Síntese comparativa',
              'Saídas de IA verificadas nas fontes', 'Tarefas humanas e de IA documentadas', 'Decisões reprodutíveis',
              'Cadeia fonte, afirmação, conclusão', 'Histórico de versões', 'Lacunas, questões abertas e limitações']
RESPOSTA = {'yes': 'sim', 'partial': 'parcial', 'no': 'não'}
PRESENCA = {'yes': 'presente', 'partial': 'parcial', 'no': 'ausente'}
ARQ = {'impl': 'implementado', 'plan': 'planejado', 'none': 'não usado'}
ETAPA = {'done': 'concluída', 'doing': 'em andamento', 'todo': 'não iniciada'}
BASE_FUTURO = {'evidence': 'evidência', 'speculative': 'especulativa'}
VALIDADE = [('construct', 'Constructo'), ('internal', 'Interna'), ('external', 'Externa'), ('ecological', 'Ecológica'),
            ('measurement', 'Medição'), ('reliability', 'Confiabilidade'), ('bias', 'Viés dos pesquisadores')]
RELACOES = {'related': 'relaciona-se com', 'depends': 'depende de', 'supports': 'apoia', 'extends': 'estende',
            'challenges': 'questiona'}
PLURAL = {'relaciona-se com': 'relacionam-se com', 'depende de': 'dependem de', 'apoia': 'apoiam', 'estende': 'estendem',
          'questiona': 'questionam'}
DETALHES = [('objective', 'Objetivo'), ('tools', 'Ferramentas'), ('input', 'Entrada'), ('procedures', 'Procedimentos'),
            ('output', 'Saída'), ('human', 'Tarefas humanas'), ('ai', 'Tarefas de IA'), ('worked', 'O que funcionou'),
            ('failed', 'O que falhou'), ('handled', 'Como foi tratado'), ('changes', 'O que mudou'),
            ('next', 'Próximos passos')]
INFRA = [('os', 'Sistema operacional'), ('hardware', 'Hardware'), ('cpu', 'Processador'), ('gpu', 'GPU'), ('ram', 'RAM'),
         ('software', 'Software'), ('languages', 'Linguagens'), ('libraries', 'Bibliotecas'), ('models', 'Modelos'),
         ('apis', 'Interfaces'), ('cloud', 'Serviços em nuvem'), ('env', 'Ambiente de processamento'),
         ('params', 'Parâmetros')]
CORPUS = [('considered', 'Registros considerados'), ('duplicates', 'Duplicatas removidas'),
          ('retrieved', 'Recuperados (texto obtido)'), ('screened', 'Triados'), ('excluded', 'Excluídos'),
          ('analyzed', 'Analisados em profundidade'), ('included', 'Incluídos na síntese')]

CHAVES = set(re.findall(r'^@\w+\{([^,]+),', (ARTIGO / 'refs.bib').read_text(encoding='utf-8'), re.M))
TROCAS = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}',
          '~': r'\textasciitilde{}', '^': r'\textasciicircum{}', '→': r'$\rightarrow$', '≥': r'$\geq$', '≤': r'$\leq$',
          '×': r'$\times$'}


URL = re.compile(r'(https?://[^\s,;()]*[^\s,;().])')


def tex(valor):
    """Texto simples do formulário para LaTeX. Endereços viram \\url{}, para continuarem clicáveis e quebrarem linha."""
    partes = URL.split(str('' if valor is None else valor).strip())
    return ''.join(rf'\url{{{p}}}' if i % 2 else _texto(p) for i, p in enumerate(partes))


def _texto(valor):
    """O texto fora dos endereços. Aspas retas viram aspas tipográficas (a aspa é ativa no babel)."""
    s = ''.join(TROCAS.get(ch, ch) for ch in valor)
    s = re.sub(r'"([^"]*)"', r"``\1''", s).replace('"', "''")
    for chave in CHAVES:
        s = re.sub(rf'(?<![\w\\{{]){re.escape(chave)}(?![\w}}])', lambda _: rf'\cite{{{chave}}}', s)
    return s


def frase(valor):
    """Primeira letra em maiúscula, salvo em nomes que se escrevem em minúscula (macOS, gemma3:12b)."""
    s = tex(valor)
    primeira = (s.split(' ', 1)[0]).rstrip(',;:.')
    if re.search(r'[A-Z0-9:]', primeira[1:]):
        return s
    return s[:1].upper() + s[1:]


def milhar(n):
    return f'{n:,}'.replace(',', '.') if isinstance(n, int) else tex(n)


def data_br(iso):
    a, m, d = iso.split('-')
    return f'{d}/{m}/{a}'


def tabela(colunas, titulos, linhas, legenda, rotulo, fonte=r'\footnotesize'):
    """longtable com cabeçalho repetido a cada página."""
    cab = ' & '.join(titulos) + r' \\'
    out = [r'{' + fonte, r'\setlength{\tabcolsep}{4pt}', rf'\begin{{longtable}}{{@{{}}{colunas}@{{}}}}',
           rf'\caption{{{legenda}}}\label{{{rotulo}}} \\', r'\toprule', cab, r'\midrule', r'\endfirsthead',
           r'\toprule', cab, r'\midrule', r'\endhead', r'\bottomrule', r'\endlastfoot']
    out += [' & '.join(l) + r' \\' + '\n' + r'\addlinespace[2pt]' for l in linhas]
    out += [r'\end{longtable}', '}']
    return '\n'.join(out)


def P(largura):
    return rf'L{{{largura}cm}}'


def itens(texto):
    linhas = [l for l in texto.split('\n') if l.strip()]
    return '\n'.join([r'\begin{itemize}[leftmargin=*,itemsep=1pt]'] + [rf'\item {frase(l)}' for l in linhas]
                     + [r'\end{itemize}'])


def gerar(d):
    rq, lit, kb = d['rq'], d['lit'], d['kb']
    saidas = {}

    secundarias = [l for l in rq['secondary'].split('\n') if l.strip()]
    saidas['subperguntas'] = '\n'.join(
        [r'\begin{enumerate}[leftmargin=*,itemsep=2pt]'] + [rf'\item {tex(q)}' for q in secundarias[1:]]
        + [r'\end{enumerate}'])

    saidas['versoes'] = tabela(
        P(1.6) + P(8.2) + P(4.4), ['Data', 'Redação nova (e tipo de mudança)', 'Motivo registrado'],
        [[data_br(h['date']), rf"{tex(h['revised'])} \emph{{({tex(h['type']).lower()})}}", frase(h['reason'])]
         for h in rq['history']],
        'Versões da pergunta de pesquisa. A primeira linha parte de três propostas de 8 de outubro, transcritas no texto.',
        'tab:versoes')
    saidas['propostas'] = tex(rq['history'][0]['original'])
    saidas['reflexao-pergunta'] = tex(rq['reflection'])
    saidas['escopo'] = (rf"\paragraph{{Escopo inicial.}} {tex(rq['scopeInitial'])}" + '\n\n'
                        + rf"\paragraph{{Escopo atual.}} {tex(rq['scopeCurrent'])}")

    m = lit['mapping']
    campos = [('areas', 'Áreas'), ('traditions', 'Tradições teóricas'), ('methods', 'Tendências metodológicas'),
              ('concepts', 'Conceitos recorrentes'), ('themes', 'Temas emergentes'), ('authors', 'Autores centrais'),
              ('gaps', 'Lacuna'), ('alreadyAddressed', 'A pergunta já foi abordada?')]
    bloco = [r'\begin{description}[leftmargin=0.6cm,style=nextline,itemsep=3pt]']
    bloco += [rf'\item[{r}] {frase(m[k])}' for k, r in campos if m.get(k)]
    bloco += [r'\end{description}']
    saidas['mapeamento'] = '\n'.join(bloco)
    obras = m['publications'].split('\n')
    notas = [l for l in obras if l.startswith('Também ')]  # observação que não é obra: parágrafo depois da lista
    saidas['publicacoes'] = (itens('\n'.join(l for l in obras if l not in notas))
                             + ''.join('\n\n' + tex(l) for l in notas))

    saidas['arquitetura'] = tabela(
        P(2.8) + P(1.9) + P(4.2) + P(5.3), ['Etapa', 'Situação', 'Ferramenta e parâmetros', 'O que faz'],
        [[r, ARQ[kb['arch'][k]['status']],
          '; '.join(x for x in (tex(kb['arch'][k]['tool']), tex(kb['arch'][k]['params'])) if x),
          frase(kb['arch'][k]['desc'])] for k, r in ETAPAS_ARQ],
        'Etapas do processamento da base.', 'tab:arquitetura')
    saidas['elementos'] = tabela(
        P(3.8) + P(1.7) + P(9.0), ['Elemento', 'Situação', 'Onde ou como'],
        [[nome, PRESENCA[kb['checklist'][f'e{i}']], frase(kb['checklist'][f'w{i}'])]
         for i, nome in enumerate(ELEMENTOS_BASE)],
        'Elementos presentes na base de conhecimento.', 'tab:elementos')

    rotulos = {n['id']: (rf"\cite{{{n['label']}}}" if n['label'] in CHAVES else tex(n['label']))
               for n in d['graphs']['concept']['nodes']}
    nomes = {n['id']: n['label'] for n in d['graphs']['concept']['nodes']}

    def verbo(e):
        v = RELACOES.get(e['type'], tex(e['type']))
        nome = nomes[e['source']]
        return PLURAL.get(v, v) if nome not in CHAVES and nome.split()[0].endswith('s') else v

    saidas['grafo'] = tabela(
        P(3.6) + P(2.2) + P(3.6) + P(4.8), ['De', 'Relação', 'Para', 'Justificativa registrada'],
        [[rotulos[e['source']], verbo(e), rotulos[e['target']], frase(e.get('note', ''))]
         for e in d['graphs']['concept']['edges']],
        rf"Grafo conceitual: {len(d['graphs']['concept']['nodes'])} nós e "
        rf"{len(d['graphs']['concept']['edges'])} relações. Montado pelo assistente; cada justificativa diz a página ou "
        "o que foi lido; revisão superficial do grupo, sem conferência na fonte.", 'tab:grafo')

    saidas['limitacoes'] = tabela(
        P(3.2) + P(4.8) + P(3.2) + P(3.0), ['Categoria', 'Descrição', 'Impacto', 'Mitigação'],
        [[tex(l['category']), frase(l['description']), frase(l['impact']), frase(l['mitigation'])]
         for l in d['limits']['items']], 'Limitações por categoria.', 'tab:limitacoes')
    saidas['validade'] = tabela(
        P(3.6) + P(1.8) + P(9.0), ['Ameaça', 'Aplica-se?', 'Como se manifesta'],
        [[r, d['limits']['validity'][k]['applies'], frase(d['limits']['validity'][k]['notes'])] for k, r in VALIDADE],
        'Ameaças à validade.', 'tab:validade', r'\small')
    saidas['futuro'] = tabela(
        P(3.6) + P(2.8) + P(3.8) + P(4.0), ['Direção', 'Tipo e base', 'O que motiva e o que falta', 'Método e evidência'],
        [[frase(f['title']), rf"{tex(f['type'])} ({BASE_FUTURO[f['basis']]})",
          rf"{frase(f['finding'])}; {tex(f['gap'])}", rf"{frase(f['method'])} ({tex(f['motivation'])})"]
         for f in d['future']], 'Direções de pesquisa futura.', 'tab:futuro')

    saidas['etapas'] = tabela(
        P(4.2) + P(2.2) + P(8.0), ['Etapa', 'Situação', 'Saída ou próximo passo'],
        [[tex(s['name']), ETAPA[s['status']],
          frase((s.get('next') if s['status'] == 'todo' else s.get('output') or '').replace('\n', ' '))]
         for s in d['workflow']['stages']], 'Etapas da pesquisa e situação.', 'tab:etapas-fluxo')
    blocos = []
    for s in d['workflow']['stages']:
        campos_s = [(r, s[k]) for k, r in DETALHES if s.get(k)]
        if len(campos_s) < 4:
            continue
        linhas = [rf"\multicolumn{{2}}{{@{{}}l}}{{\bfseries {tex(s['name'])}}} \\*[2pt]"]
        for i, (r, v) in enumerate(campos_s):  # \\* impede quebra de página dentro da etapa
            fim = r' \\' if i == len(campos_s) - 1 else r' \\*'
            linhas.append(rf"{r} & {frase(v.replace(chr(10), ' '))}{fim}")
        blocos.append('\n'.join(linhas))
    cab = r'Campo & Registro \\'
    saidas['etapas-detalhe'] = '\n'.join(
        [r'{\small', r'\setlength{\tabcolsep}{4pt}', r'\renewcommand{\arraystretch}{1.15}',
         r'\begin{longtable}{@{}L{3cm}L{11.4cm}@{}}', r'\caption{Detalhe das etapas executadas.}\label{tab:etapas-detalhe} \\',
         r'\toprule', cab, r'\midrule', r'\endfirsthead', r'\toprule', cab, r'\midrule', r'\endhead',
         r'\bottomrule', r'\endlastfoot', '\n\\midrule\n'.join(blocos), r'\end{longtable}', '}'])
    saidas['automacao'] = rf"\paragraph{{Automação e intervenção humana.}} {tex(d['workflow']['reflection'])}"

    saidas['buscas'] = tabela(
        P(2.7) + P(1.8) + 'c' + 'rr' + P(6.0), ['Base', 'Data', 'F.', 'Iniciais', 'Recup.', 'Observação'],
        [[tex(s['engine']), data_br(s['date']), re.match(r'Fórmula (\d)', s['notes']).group(1), milhar(s['initial']),
          milhar(s['retrieved']), tex(re.sub(r'^Fórmula \d \([^)]*\)\.\s*', '', s['notes']))] for s in lit['searches']],
        'Buscas executadas, uma linha por busca. F.: número da fórmula.', 'tab:buscas')
    saidas['filtros'] = '\n'.join(
        [r'\begin{description}[leftmargin=0.6cm,itemsep=1pt]']
        + [rf"\item[{tex(base)}:] {frase(filtro)}"
           for base, filtro in dict((s['engine'], s['filters']) for s in lit['searches']).items()]
        + [r'\end{description}'])
    saidas['outras-estrategias'] = tex(lit['otherStrategies'])

    c = lit['corpus']
    saidas['corpus'] = tabela(
        P(6.0) + 'r', ['Etapa', 'Número'],
        [[r, milhar(c[k]) if c[k] != '' else 'não registrado'] for k, r in CORPUS],
        'Composição do corpus. Os zeros são de triagem não iniciada.', 'tab:composicao', r'\small')

    saidas['criterios'] = '\n'.join([r'\paragraph{Inclusão.}', itens(rq['inclusion']), r'\paragraph{Exclusão.}',
                                     itens(rq['exclusion'])])

    z = d['zotero']
    saidas['zotero'] = tabela(
        P(5.6) + P(2.6), ['Passo da gestão bibliográfica', 'Marcado'],
        [[nome, 'sim' if z['checklist'][f's{i}'] else 'não'] for i, nome in enumerate(PASSOS_ZOTERO)],
        'Passos de gestão bibliográfica usualmente atribuídos ao Zotero, marcados quando a pesquisa os faz, com qualquer ferramenta.',
        'tab:passos', r'\small')
    saidas['zotero-notas'] = '\n\n'.join(tex(p) for p in z['notes'].split('\n\n'))

    saidas['sistemas-ia'] = tabela(
        P(2.7) + P(2.4) + P(4.15) + P(2.2) + P(2.4), ['Sistema', 'Modelo e período', 'Tarefas', 'Prompts', 'Verificação'],
        [[tex(a['system']), rf"{tex(a['version'])}; {tex(a['dates'])}", frase(a['tasks']), frase(a['prompts']),
          frase(a['verification'])] for a in d['contrib']['ai']], 'Sistemas de IA usados.', 'tab:sistemas-ia')
    saidas['declaracao-ia'] = tex(d['contrib']['statement'])

    saidas['alternativos'] = tabela(
        P(5.2) + P(2.3) + P(6.9), ['Fluxo', 'Situação', 'Avaliação'],
        [[frase(a['name']), tex(a['used']), frase(a['notes'])] for a in d['workflow']['alternatives']],
        'Fluxos alternativos.', 'tab:alternativos')
    saidas['reflexoes'] = tabela(
        P(2.4) + P(2.9) + P(2.9) + P(2.7) + P(2.9),
        ['Etapa', 'Funcionou', 'Não funcionou', 'Tratamento e mudança', 'Sem solução'],
        [[tex(r['stage']), frase(r['worked']), rf"{frase(r['notWorked'])} ({tex(r['why'])})",
          rf"{frase(r['how'])}; {tex(r['changed'])}", frase(r['unresolved'])] for r in d['limits']['reflections']],
        'Reflexões por etapa.', 'tab:reflexoes')

    saidas['afirmacoes'] = tabela(
        P(7.0) + P(2.4) + P(1.0) + P(3.6), ['Afirmação', 'Fonte', 'Pág.', 'Situação'],
        [[tex(x['claim']), tex(x['source'].split('— ')[-1]), tex(x['page']) or '---',
          rf"conferência na fonte pendente; {tex(x['comments'])}"] for x in d['claims']],
        'Afirmações registradas para conferência na fonte. O grupo fez só revisão superficial.', 'tab:afirmacoes')
    a = d['audits'][0]
    saidas['auditoria'] = '\n'.join(
        [r'\begin{description}[leftmargin=0.6cm,itemsep=0pt]']
        + [rf'\item[{r}:] {frase(a[k])}' for k, r in [('tool', 'Sistema'), ('task', 'Tarefa'), ('reviewer', 'Revisor'),
                                                      ('prompt', 'Pedido'), ('output', 'Saída'),
                                                      ('disagreements', 'Desacordos'), ('decision', 'Decisão')]]
        + [r'\end{description}'])
    e = d['compare']['experiments'][0]
    saidas['comparacao'] = '\n'.join(
        [r'\begin{description}[leftmargin=0.6cm,itemsep=0pt]']
        + [rf'\item[{r}:] {frase(data_br(e[k]) if k == "date" else e[k])}' for k, r in
           [('date', 'Data'), ('systems', 'Sistemas'), ('docs', 'Entrada'), ('questions', 'Tarefa'),
            ('accuracy', 'Exatidão'), ('omissions', 'Omissões'), ('conclusion', 'Conclusão')]]
        + [r'\end{description}'])

    saidas['descricao-base'] = tex(kb['description'])
    q = d['assessment']['answers']
    saidas['maturidade'] = tabela(
        'r' + P(4.2) + P(1.4) + P(8.15), ['Nº', 'Pergunta', 'Resposta', 'Evidência'],
        [[str(i), nome, RESPOSTA[q[f'q{i}']['v']], tex(q[f'q{i}']['ev'])] for i, nome in enumerate(MATURIDADE, 1)],
        'Diagnóstico de maturidade, instrumento pedagógico e não validado.', 'tab:maturidade')

    saidas['infra'] = tabela(
        P(3.8) + P(10.8), ['Item', 'Valor'], [[r, frase(d['infra'][k])] for k, r in INFRA],
        'Infraestrutura técnica.', 'tab:infra')
    saidas['reprodutibilidade'] = tex(d['report']['reproducibility'])
    return {f'{nome}.tex': CABECALHO + corpo + '\n' for nome, corpo in saidas.items()}


def main():
    verificar = '--verificar' in sys.argv[1:]
    d = json.loads(ENTRADA.read_text(encoding='utf-8'))
    d.pop('project', None)  # integrantes e e-mail ficam fora, mesmo que um JSON exportado venha parar aqui
    saidas = gerar(d)
    if verificar:
        erradas = [n for n, t in saidas.items()
                   if not (SAIDA / n).is_file() or (SAIDA / n).read_text(encoding='utf-8') != t]
        sobras = [p.name for p in SAIDA.glob('*.tex') if p.name not in saidas]
        if erradas or sobras:
            print('divergem do formulário: ' + ', '.join(sorted(erradas + sobras)), file=sys.stderr)
            return 1
        print(f'{len(saidas)} tabelas em dia com o formulário')
        return 0
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, texto in saidas.items():
        (SAIDA / nome).write_text(texto, encoding='utf-8')
    print(f'{len(saidas)} arquivos gravados em {SAIDA.relative_to(AQUI)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
