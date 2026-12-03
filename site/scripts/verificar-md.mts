// Pré-checagem rápida dos Markdown de terceiros ou extraídos (referencias-md e fontes-abertas), que não passam pelas rotinas de coerência:
// acha, sem rodar o build inteiro (minutos), o que derrubaria a compilação do Docusaurus.
//   - link ou imagem com URL que `new URL(url, 'unspecified://')` não aceita (autolink de trecho de código, por exemplo);
//   - título `# ` com barra invertida (o Docusaurus o grava como literal JavaScript e a compilação falha);
//   - `<` solto fora de tabela HTML (vira HTML ou autolink inesperado).
// Uso, de dentro de site/:  node scripts/verificar-md.mts [pasta...]   (padrão: as duas pastas acima); sai com 1 se achar algo.
import {existsSync, readdirSync, readFileSync, statSync} from 'node:fs';
import {join, dirname, relative} from 'node:path';
import {fileURLToPath} from 'node:url';
import {unified} from 'unified';
import remarkParse from 'remark-parse';
import remarkGfm from 'remark-gfm';
import {visit} from 'unist-util-visit';
import type {Definition, Heading, Image, Link} from 'mdast';

const aqui = dirname(fileURLToPath(import.meta.url));
const raiz = join(aqui, '..', '..');
const pastas = process.argv.slice(2).length
  ? process.argv.slice(2)
  : [join(raiz, '05-pesquisa', 'referencias-md'), join(raiz, '05-pesquisa', 'referencias-pdf', 'fontes-abertas')];

function* arquivos(dir: string): Generator<string> {
  for (const nome of readdirSync(dir)) {
    const caminho = join(dir, nome);
    if (statSync(caminho).isDirectory()) yield* arquivos(caminho);
    else if (nome.endsWith('.md')) yield caminho;
  }
}

const processador = unified().use(remarkParse).use(remarkGfm);
let problemas = 0;
let total = 0;
for (const pasta of pastas) {
  if (!existsSync(pasta)) continue; // pasta que ainda não existe neste repositório
  for (const arq of arquivos(pasta)) {
    total += 1;
    const texto = readFileSync(arq, 'utf8');
    const rel = relative(raiz, arq);
    const corpo = texto.replace(/^---\n[\s\S]*?\n---\n/, '');
    const falha = (msg: string) => {
      problemas += 1;
      console.log(`${rel}: ${msg}`);
    };
    const arvore = processador.parse(texto);
    visit(arvore, ['link', 'image', 'definition'], (visitado) => {
      const no = visitado as Link | Image | Definition;
      try {
        new URL(no.url, 'unspecified://');
      } catch {
        falha(`URL inválida em ${no.type}: ${String(no.url).slice(0, 60)}`);
      }
    });
    visit(arvore, 'heading', (no: Heading) => {
      if (no.depth === 1) {
        const t = no.children.map((c) => ('value' in c ? c.value : '')).join('');
        if (/\\/.test(t)) falha(`título H1 com barra invertida: ${t.slice(0, 60)}`);
      }
    });
    const semTabelas = corpo.replace(/<table>[\s\S]*?<\/table>/g, '');
    const solto = semTabelas.match(/<(?!!--)[A-Za-z/][^>\n]{0,60}/g);
    if (solto && !rel.includes('fontes-abertas')) falha(`${solto.length} "<" solto(s) fora de tabela, por exemplo: ${solto[0]}`);
  }
}
console.log(`verificar-md: ${total} arquivos, ${problemas} problema(s)`);
process.exit(problemas ? 1 : 0);
