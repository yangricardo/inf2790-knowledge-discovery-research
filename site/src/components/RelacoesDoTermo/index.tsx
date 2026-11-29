import React, {type ReactNode} from 'react';
import ChipTermo from '../ChipTermo';
import {relacoesDo, type TipoDeRelacao} from '../../dados/relacoes';
import type {IndiceTermos} from '../../../esquema-termos.mts';

const TITULOS: Record<TipoDeRelacao, string> = {'mais amplo': 'Mais amplo', 'mais específico': 'Mais específico', relacionado: 'Relacionado'};

/** Termos ligados a um termo no vocabulário; cada um leva à própria página. Não aparece se não houver relação. */
export default function RelacoesDoTermo({dados, id}: {dados: IndiceTermos; id: string}): ReactNode {
  const relacoes = relacoesDo(dados, id);
  if (!relacoes.length) return null;
  const termos = new Map(dados.termos.map((t) => [t.id, t]));
  return (
    <div>
      {(Object.keys(TITULOS) as TipoDeRelacao[]).map((tipo) => {
        const doTipo = relacoes.filter((r) => r.tipo === tipo);
        return doTipo.length ? (
          <p key={tipo}>
            {TITULOS[tipo]}: {doTipo.map((r) => <ChipTermo key={r.id} termo={termos.get(r.id)!} />)}
          </p>
        ) : null;
      })}
    </div>
  );
}
