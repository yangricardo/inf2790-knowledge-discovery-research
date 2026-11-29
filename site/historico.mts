// Data de "Última atualização": o Docusaurus a lê do git. Fora de dois casos ela é verdadeira; neles, é omitida:
// no `npm start` o Docusaurus mostra uma data inventada (de 2018) para o servidor ficar rápido; numa cópia rasa do
// repositório (padrão da Vercel e do checkout do GitHub), a maioria das páginas sairia com a data do commit mais
// antigo copiado.
import { execFileSync } from 'node:child_process';

/** A pasta está num repositório git com o histórico inteiro? Sem git, a resposta é não. */
export function historicoCompleto(pasta: string): boolean {
  try {
    const saida = execFileSync('git', ['rev-parse', '--is-shallow-repository'], {
      cwd: pasta,
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'ignore'],
    });
    return saida.trim() === 'false';
  } catch {
    return false;
  }
}

/**
 * `comando` é o do Docusaurus (`start`, `build`) e `modo` é o NODE_ENV. O comando vale mesmo que o terminal ou o
 * programa que abriu o servidor traga um NODE_ENV de fora, caso em que o aviso de data simulada aparece mesmo assim.
 */
export function mostrarData(comando: string | undefined, modo: string | undefined, completo: boolean): boolean {
  return comando !== 'start' && modo !== 'development' && completo;
}
