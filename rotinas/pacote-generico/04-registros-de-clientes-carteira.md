# 04. Registros de clientes / carteira

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-04` — Registros de clientes / carteira
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE o contexto de cada cliente fica espalhado entre reuniões, mensagens e fichas, e se perde entre uma conversa e outra. TEM QUE manter a ficha do cliente atualizada com fonte e data. QUANDO há reunião, evento ou mudança no cliente.
- **Galt responsável:** [`galt-conhecimento`](../../galts/conhecimento.md)
- **Galts de apoio:** [`galt-coordenador`](../../galts/coordenador.md)
- **Papel dos Galts:** Conhecimento como responsável
- **Dono humano e revisor:** responsável pela carteira (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- De hora em hora e no fim do dia, em dias úteis. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Listar reuniões do dia e eventos novos por cliente | determinístico | consulta estruturada |
| 2 | Sincronizar campos estruturados (datas, etapas, próximos passos) na ficha | determinístico | mapeamento fixo de campos |
| 3 | Resumir o contexto novo do cliente, separando fato, relato e hipótese | LLM | interpretação de texto livre |
| 4 | Registrar na ficha interna com fonte e data | determinístico | gravação interna, sem efeito externo |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Grava só em base interna. Dados pessoais de pessoas do cliente ficam só no repositório/base do próprio cliente.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron: de hora em hora / fim do dia] --> B[Listar reuniões e eventos novos por cliente]
  B --> C{Há novidade?}
  C -- não --> Z[Registrar checagem]
  C -- sim --> D[Sincronizar campos estruturados]
  D --> E[LLM: resumir contexto novo com fonte]
  E --> F[Registrar na ficha interna]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Cada evento novo do dia está refletido na ficha do cliente, com fonte e data.
- **Parada / escalonamento:** Fonte indisponível ou sem permissão: registrar lacuna; conflito entre fontes: não sobrescrever, escalar.
- **Como medir:** Fichas com atualização pendente após evento; baseline e meta: <preencha>

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-conhecimento`](../../galts/conhecimento.md); apoio: [`galt-coordenador`](../../galts/coordenador.md) |
| Skills | Atualização de ficha de cliente (skill a gerar) |
| Rotinas | Esta rotina (categoria 04) |
| Fluxos de trabalho | — |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel da carteira (clientes, etapas, próximos passos) |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
