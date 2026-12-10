# Contrato de sessão: abertura, checkpoint, handoff e fechamento

Genérico, adaptado do contrato de sessão do G4 Framework. Vale para qualquer harness; a forma de gravar (arquivo, banco, ferramenta de memória) é do harness, o **conteúdo** é este.

## Identidade do trabalho (`work_id`)
- Formato: `<cliente-ou-area>-<assunto>-<AAAA-MM-DD>` (data de início), minúsculas, sem acento, com hífens.
- Antes de criar, procurar de forma limitada se já existe trabalho com o mesmo resultado esperado; se existir, **reutilizar**.
- Criar novo só quando muda o resultado esperado (outro entregável, cliente ou iniciativa). Conversa nova, outro dia ou outro agente não justificam `work_id` novo.
- Proibido: ids de conversa, hashes, prefixos de teste.

## Abertura (barata)
1. Carregar só o necessário: `AGENTS.md`, o Galt em uso, `empresa/` e a skill/rotina em uso. Não ler o repositório inteiro.
2. Se há `work_id`, retomar o último estado (resume). Se não, ver a regra acima.
3. Em construção ou configuração de cliente: rodar `python3 scripts/proximo_passo.py` e seguir o [roteiro de onboarding](../onboarding/ROTEIRO.md), que aplica [`framework/ABERTURA.md`](../framework/ABERTURA.md). O estado do onboarding (`onboarding/estado.json`) é a parte versionada do estado da sessão: passo atual, modo e decisões com quem e quando.

## Checkpoint
Só em: **marco** (entrega, PR pronto), **decisão humana**, **handoff** e **fechamento**. Não a cada passo.

Conteúdo mínimo: objetivo, responsável, aceite, estágio, evidências (links/ids, não textos longos), decisões com quem decidiu e quando (com fuso), modo da abertura e próximos passos. Em conflito de versão, retomar o estado, reconciliar e repetir. Nunca repetir uma escrita depois de timeout sem antes reler se ela já entrou.

## Handoff
Quando a frente muda de dono (entre Galts ou para uma pessoa):
- checkpoint de handoff com: de quem, para quem, o que foi entregue, evidência, pendências e próximo passo;
- o novo dono aceita explicitamente antes de agir;
- o mesmo `work_id` acompanha o trabalho; nada de base paralela por Galt.

## Fechamento (obrigatório ao fim do trabalho)
1. Identificar o `work_id`.
2. Se houve código ou documento versionado: commit só do escopo da sessão; push e merge na branch principal somente com autorização explícita (`empresa/alcadas.md`).
3. Checkpoint final e **uma** releitura conferindo que gravou.
4. Um registro consolidado do que foi feito, decidido e aprendido (não um por passo).
5. Marcar a sessão como encerrada.

## Comunicação (resumo do contrato)
- "Preparar mensagem" produz rascunho; "enviar" só com ordem explícita dentro do escopo.
- Resolver o destino pelo assunto, conferir canal/thread atual e usar a thread original quando for resposta.
- Confirmar o envio por releitura (mensagem, canal, link). **Timeout após envio é resultado desconhecido**: procurar a mensagem no destino antes de tentar de novo.
- Sem ferramenta ou permissão: entregar o rascunho e o destino identificado, dizendo que não houve envio.

## Limites comuns
Não enviar, publicar, fazer merge na branch principal, deploy, conceder acesso nem compartilhar sem confirmação humana. Segredos nunca em chat, repositório, log ou mensagem.
