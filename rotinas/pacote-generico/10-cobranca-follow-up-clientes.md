# 10. Cobrança e follow-up com clientes

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-10` — Cobrança e follow-up com clientes
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE pendências combinadas com clientes ficam paradas porque ninguém lembra de cobrar. TEM QUE preparar o follow-up certo, no momento certo, citando a mensagem original. QUANDO chega o dia fixo de cobrança ou o prazo combinado.
- **Galt responsável:** [`galt-comunicacao`](../../galts/comunicacao.md)
- **Galts de apoio:** [`galt-coordenador`](../../galts/coordenador.md)
- **Papel dos Galts:** Comunicação como responsável
- **Dono humano e revisor:** responsável pela relação com o cliente (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Dias fixos da semana e prazos combinados, em dias úteis. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Listar pendências abertas com cliente e a data combinada | determinístico | consulta estruturada |
| 2 | Selecionar as vencidas ou próximas do prazo e achar a mensagem original | determinístico | comparação de datas e thread |
| 3 | Redigir rascunho de follow-up com referência à mensagem original | LLM | redação com tom do cliente |
| 4 | Colocar na caixa de saída | determinístico | nunca envia direto |
| 5 | Pessoa aprova, edita ou descarta | humano | registra decisão |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- **Caixa de saída com aprovação humana** para todo envio a cliente (`empresa/alcadas.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Dia fixo de cobrança ou prazo combinado] --> B[Listar pendências com cliente]
  B --> C[Selecionar vencidas e achar mensagem original]
  C --> D{Há pendência a cobrar?}
  D -- não --> Z[Registrar: nada a cobrar]
  D -- sim --> E[LLM: rascunho citando a mensagem original]
  E --> F[Caixa de saída]
  F --> G{Pessoa aprova?}
  G -- sim --> H[Enviar e registrar]
  G -- editar --> E
  G -- não --> I[Descartar e registrar motivo]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Toda pendência vencida do período tem rascunho de follow-up na caixa de saída ou justificativa registrada.
- **Parada / escalonamento:** 2 rascunhos recusados para o mesmo cliente: parar e escalar; sem mensagem original localizada: marcar lacuna, não inventar referência.
- **Como medir:** Pendências vencidas sem follow-up; taxa de rascunhos aprovados sem edição; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-comunicacao`](../../galts/comunicacao.md); apoio: [`galt-coordenador`](../../galts/coordenador.md) |
| Skills | Redação de follow-up (skill a gerar) |
| Rotinas | Esta rotina (categoria 10) |
| Fluxos de trabalho | Fluxo de acompanhamento de pendências do cliente |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | — |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
