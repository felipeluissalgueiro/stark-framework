# Exemplo 4: follow-up com clientes (construído)

Instancia a categoria [10. Cobrança e follow-up com clientes](../../pacote-generico/10-cobranca-follow-up-clientes.md) no padrão do [`TEMPLATE-ROTINA.md`](../TEMPLATE-ROTINA.md). Exemplo genérico: nenhum dado de cliente real.

## 1. Identidade
- **Nome / ID:** `rotina-exemplo-follow-up-clientes`
- **Problema escrito:** HOJE pendências combinadas com clientes ficam paradas porque ninguém lembra de cobrar. TEM QUE preparar, no dia certo, o follow-up certo, citando a mensagem original, para uma pessoa aprovar. QUANDO chega o dia fixo de cobrança ou o prazo combinado vence.
- **Galt responsável:** [`galt-comunicacao`](../../../galts/comunicacao.md)
- **Galts de apoio:** [`galt-coordenador`](../../../galts/coordenador.md)
- **Dono humano e revisor:** responsável pela relação com o cliente aprova cada rascunho. <preencha: quem, na empresa>

## 2. Gatilho
- Cron em dias fixos da semana (ex.: terça e quinta), pela manhã, em dias úteis; ou evento de prazo vencido.
- Fuso: `empresa/alcadas.md`. <preencha: dias e horário do cliente>

## 3. Passos classificados ([critérios](../DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | Tipo | Por quê | Entrada | Saída |
|---|---|---|---|---|---|
| 1 | Listar pendências abertas com clientes e a data combinada | determinístico | consulta estruturada | registro de pendências | lista de pendências |
| 2 | Selecionar as vencidas ou que vencem em até N dias | determinístico | comparação de datas | lista de pendências | pendências a cobrar |
| 3 | Localizar a mensagem original de cada pendência (thread) | determinístico | busca por id/thread | histórico de mensagens | referência da mensagem |
| 4 | Verificar se já houve follow-up recente (evitar cobrar duas vezes) | determinístico | registro de envios | registro de envios | pendências sem follow-up recente |
| 5 | Redigir rascunho de follow-up citando a mensagem original, no tom do cliente | LLM | redação | pendência + referência + `empresa/cultura-e-tom.md` | rascunho |
| 6 | Colocar o rascunho na caixa de saída | determinístico | nunca envia direto | rascunho | caixa de saída |
| 7 | Pessoa aprova, edita ou descarta | humano | efeito externo | rascunho | decisão registrada |
| 8 | Registrar o follow-up (enviado, editado ou descartado) | determinístico | registro de estado | decisão | registro atualizado |

## 4. Envio e efeitos externos
- **Todo envio a cliente passa pela caixa de saída com aprovação humana** (`empresa/alcadas.md`).
- Referência à mensagem original é obrigatória; sem ela, o rascunho sai com a lacuna marcada.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Dia fixo de cobrança ou prazo vencido] --> B[Listar pendências abertas]
  B --> C[Selecionar vencidas ou próximas do prazo]
  C --> D[Localizar mensagem original]
  D --> E{Follow-up recente já feito?}
  E -- sim --> Z[Registrar: aguardar]
  E -- não --> F[LLM: rascunho citando a mensagem original]
  F --> G[Caixa de saída]
  G --> H{Pessoa aprova?}
  H -- sim --> I[Enviar pelo canal autorizado e registrar]
  H -- editar --> F
  H -- não --> J[Descartar e registrar motivo]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** toda pendência vencida do período tem rascunho na caixa de saída, follow-up recente registrado ou justificativa.
- **Parada / escalonamento:** 2 rascunhos recusados para o mesmo cliente: parar e escalar; pendência sem dono: escalar ao Coordenador.
- **Como medir:** pendências vencidas sem follow-up; rascunhos aprovados sem edição; tempo de resposta do cliente após o follow-up. Baseline e meta: <preencha>. N do passo 2: <preencha>.
- **Lacunas e dependências:** fonte das pendências e histórico de mensagens pelo harness.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts | Comunicação (responsável), Coordenador (escalonamento) |
| Skills | Redação de follow-up (a gerar a partir de `templates/skills/_modelo/SKILL.md`) |
| Rotinas | Esta rotina; categoria 10 do pacote genérico |
| Fluxos | Fluxo de acompanhamento de pendências do cliente |
| Apps | — (se as pendências precisarem de registro compartilhado com status e histórico, isso vira app: ver o [método](../../../framework/metodo/METODO-SKILL-GALT-APP.md)) |
| Dashboards | Painel de pendências vencidas (só leitura), opcional |

## Fatos e fontes
- Estrutura e passos vêm do pacote genérico do template (categoria 10) e do `TEMPLATE-ROTINA.md`. Não há dado de cliente neste exemplo.

## Hipóteses
- Frequências, limites e horários sugeridos são pontos de partida, a confirmar com o cliente.

## Lacunas
- Fontes reais, dono humano e metas: <preencha>.

## Exemplo de saída (dados de exemplo)
```
Caixa de saída — follow-up
Cliente: <cliente>
Pendência: <pendência combinada> (prazo: <data>)
Referência: mensagem original de <data>
Rascunho: "Retomando a mensagem de <data> sobre <pendência>. Conseguiu avançar?"
Estado: aguardando aprovação
```
