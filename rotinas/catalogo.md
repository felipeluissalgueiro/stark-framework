# Pacote genérico de rotinas

Cada arquivo descreve uma categoria adaptável a qualquer empresa, no padrão do [`TEMPLATE-ROTINA.md`](construcao/TEMPLATE-ROTINA.md): Galt responsável, passos classificados em LLM × determinístico ([critérios](construcao/DECISAO-LLM-OU-WORKFLOW.md)), fluxograma e ligações com as [seis categorias de template](../templates/README.md). Prompt de referência: [`framework/gerador/prompts/rotinas-fluxos.md`](../framework/gerador/prompts/rotinas-fluxos.md). Só os campos que dependem do cliente ficam como `<preencha>`. Todo envio a terceiros passa por aprovação humana.

| # | Categoria | Tipo geral | Galt responsável | Galts de apoio |
|---|---|---|---|---|
| 01 | [Abertura, briefing e planejamento do dia/semana](pacote-generico/01-abertura-briefing-planejamento.md) | Híbrido | `galt-coordenador` | `galt-conhecimento` |
| 02 | [Radar de agenda e confirmação de reuniões](pacote-generico/02-radar-agenda-confirmacao-reunioes.md) | Híbrido | `galt-coordenador` | `galt-comunicacao` |
| 03 | [Comunicação e caixa de entrada](pacote-generico/03-comunicacao-caixa-de-entrada.md) | Híbrido | `galt-comunicacao` | `galt-coordenador` |
| 04 | [Registros de clientes / carteira](pacote-generico/04-registros-de-clientes-carteira.md) | Híbrido | `galt-conhecimento` | `galt-coordenador` |
| 05 | [Entregas e andamento de projetos](pacote-generico/05-entregas-andamento-projetos.md) | Híbrido | `galt-coordenador` | `galt-qualidade` |
| 06 | [Planilhas e espelhos](pacote-generico/06-planilhas-e-espelhos.md) | Determinístico | `galt-qualidade` | `galt-conhecimento` |
| 07 | [Memória, backup e aprendizados](pacote-generico/07-memoria-backup-aprendizados.md) | Híbrido | `galt-conhecimento` | `galt-documentador` |
| 08 | [Resumos e fechamento semanal](pacote-generico/08-resumos-fechamento-semanal.md) | Híbrido | `galt-documentador` | `galt-coordenador` |
| 09 | [Monitor de grupos de mensageria e atrito](pacote-generico/09-monitor-mensageria-atrito.md) | Híbrido | `galt-adocao` | `galt-comunicacao` |
| 10 | [Cobrança e follow-up com clientes](pacote-generico/10-cobranca-follow-up-clientes.md) | Híbrido | `galt-comunicacao` | `galt-coordenador` |
| 11 | [Pós-reunião (varredura, resumo e handoff)](pacote-generico/11-pos-reuniao.md) | Híbrido | `galt-documentador` | `galt-coordenador`, `galt-conhecimento` |
| 12 | [Watchers determinísticos](pacote-generico/12-watchers-deterministicos.md) | Determinístico | `galt-qualidade` | `galt-seguranca-dados` |
| 13 | [Boas-vindas e onboarding](pacote-generico/13-boas-vindas-onboarding.md) | Híbrido (template fixo + LLM) | `galt-adocao` | `galt-comunicacao` |
| 14 | [Suporte e monitor de bugs](pacote-generico/14-suporte-monitor-de-bugs.md) | Híbrido | `galt-qualidade` | `galt-documentador` |

## Origem do pacote
Inspirado no inventário de **42 rotinas** de bots operacionais de um time (39 de trabalho + 3 fora do contexto de empresa). As 42 foram agrupadas em 14 categorias genéricas. Ficaram de fora do genérico: rotinas temporárias/únicas (5), 1 rotina de entrada por dispositivo específico, 1 rotina específica do time de origem e 3 rotinas fora do contexto de empresa (nunca entram em templates).

| Categoria | Rotinas de origem (quantas) |
|---|---|
| 01 | 5 |
| 02 | 2 |
| 03 | 2 |
| 04 | 2 |
| 05 | 3 |
| 06 | 1 |
| 07 | 2 |
| 08 | 2 |
| 09 | 2 |
| 10 | 2 |
| 11 | 3 |
| 12 | 1 |
| 13 | 2 |
| 14 | 3 |
