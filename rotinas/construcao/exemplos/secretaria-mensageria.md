# Exemplo 1: secretária de mensageria (construído)

Instancia a categoria [09. Monitor de grupos de mensageria e atrito](../../pacote-generico/09-monitor-mensageria-atrito.md) no padrão do [`TEMPLATE-ROTINA.md`](../TEMPLATE-ROTINA.md), com foco em **responder e cobrar**. Exemplo genérico: nenhum dado de cliente real e nenhum canal específico (o canal é o que o cliente já usa, em `empresa/stack-e-contas.md`).

## 1. Identidade
- **Nome / ID:** `rotina-exemplo-secretaria-mensageria`
- **Problema escrito:** HOJE mensagens e pendências em grupos de clientes se perdem; ninguém lembra de responder ou cobrar. TEM QUE listar o que ficou sem resposta ou sem prazo e propor rascunho de resposta ou cobrança, citando a mensagem. QUANDO chegam mensagens novas nos grupos autorizados, em horário comercial.
- **Galt responsável:** [`galt-comunicacao`](../../../galts/comunicacao.md)
- **Galts de apoio:** [`galt-conhecimento`](../../../galts/conhecimento.md) (registra pendências e decisões)
- **Dono humano e revisor:** quem cuida da relação com o cliente aprova, edita ou descarta cada rascunho. <preencha: quem, na empresa>
- **Tipo geral:** híbrido (determinístico coleta e filtra; LLM classifica e redige)

## 2. Gatilho
- Cron em horário comercial, em dias úteis, ou evento de mensagem nova. Fuso: `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([critérios](../DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | Tipo | Por quê | Entrada | Saída |
|---|---|---|---|---|---|
| 1 | Ler mensagens novas só dos grupos autorizados | determinístico | coleta por conector, só leitura | lista de grupos autorizados | mensagens novas |
| 2 | Filtrar: pergunta sem resposta, pedido, prazo citado | determinístico | regras e contadores | mensagens novas | candidatos |
| 3 | Classificar urgência e atrito e resumir o contexto | LLM | texto livre | candidatos | classificação e resumo |
| 4 | Redigir sugestão de resposta ou cobrança, citando a mensagem | LLM | tom de `empresa/cultura-e-tom.md` | resumo | rascunho |
| 5 | Colocar o rascunho na caixa de saída | determinístico | nunca envia direto | rascunho | item na caixa de saída |
| 6 | Pessoa aprova, edita ou descarta | humano | efeito externo | rascunho | decisão registrada |

## 4. Envio e efeitos externos
- Toda resposta ou cobrança a terceiros: **caixa de saída com aprovação humana** (`empresa/alcadas.md`). A rotina nunca escreve no grupo por conta própria.
- Timeout após tentativa de envio é resultado desconhecido: reler o destino antes de repetir.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron: horário comercial] --> B[Ler mensagens novas dos grupos autorizados]
  B --> C{Pergunta sem resposta, pedido ou prazo?}
  C -- não --> Z[Registrar: nada a fazer]
  C -- sim --> D[LLM: classificar urgência e resumir]
  D --> E[LLM: rascunho citando a mensagem]
  E --> F[Caixa de saída]
  F --> G{Pessoa aprova?}
  G -- sim --> H[Enviar pelo canal autorizado e registrar]
  G -- editar --> E
  G -- não --> I[Descartar e registrar motivo]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** toda pergunta sem resposta, pedido ou prazo do período virou rascunho aprovado, descartado com motivo ou pendência registrada.
- **Parada / escalonamento:** sem pendência nova, a rotina para; após 2 rascunhos recusados para o mesmo item, escala a uma pessoa; grupo não autorizado: não ler.
- **Como medir:** tempo até a primeira resposta ao cliente; pendências sem dono; rascunhos aprovados sem edição. Baseline e meta: <preencha>.
- **Lacunas e dependências:** acesso de leitura ao canal pelo harness (capacidade declarada em `harness/contexto.modelo.yaml`).

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts | Comunicação (responsável), Conhecimento (registro) |
| Skills | Classificação de urgência e redação de resposta (a gerar a partir de `templates/skills/_modelo/SKILL.md`) |
| Rotinas | Esta rotina; categoria 09 do pacote genérico |
| Fluxos | Fluxo de pendência de cliente: mensagem → rascunho → aprovação → retorno (`templates/fluxos/_modelo.md`) |
| Apps | — (se as pendências precisarem de status e histórico compartilhados, isso vira app) |
| Dashboards | — (opcional: tempo de resposta por cliente) |

## Fatos e fontes
- Estrutura e passos vêm do pacote genérico do template (categoria 09) e do `TEMPLATE-ROTINA.md`. Não há dado de cliente neste exemplo.

## Hipóteses
- Frequência de checagem, horário comercial e limite de 2 rascunhos recusados são pontos de partida, a confirmar com o cliente.

## Lacunas
- Canal real, grupos autorizados, dono humano e metas: <preencha>.

## Exemplo de saída (dados de exemplo)
```
Pendência — grupo <grupo autorizado>, <data>
Mensagem citada: <trecho curto da pergunta do cliente>
Urgência: média (pergunta sem resposta há <n> h)
Rascunho: <resposta sugerida, para aprovação>
Lacunas: prazo não foi citado pelo cliente.
```
