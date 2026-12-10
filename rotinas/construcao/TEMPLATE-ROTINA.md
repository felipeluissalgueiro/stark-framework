# Template de construção de rotina

Copie este arquivo para `rotinas/<nome>.md` na instância e preencha.

## 1. Identidade
- **Nome / ID:** <preencha>
- **Problema escrito (HOJE... TEM QUE... QUANDO...):** <preencha>
- **Galt responsável:** <preencha>
- **Dono humano e revisor:** <preencha>

## 2. Gatilho
- Cron (fuso e dias úteis) | webhook | evento | pedido humano: <preencha>

## 3. Passos classificados (LLM × determinístico)
| # | Passo | LLM ou determinístico? | Por quê | Entrada | Saída |
|---|---|---|---|---|---|
| 1 | <preencha> | determinístico | regra fixa, dado estruturado | <preencha> | <preencha> |
| 2 | <preencha> | LLM | linguagem/julgamento | <preencha> | <preencha> |

Critérios: **determinístico** quando há regra clara, dado estruturado, resultado verificável (contas, comparações, filtros, agendamento); **LLM** quando é preciso interpretar texto livre, resumir, classificar tom, redigir; **híbrido** quando o determinístico prepara e o LLM redige/explica.

## 4. Envio e efeitos externos
- Envia a terceiros? Altera dados? → **caixa de saída com aprovação humana**: <preencha>

## 5. Fluxograma (mermaid)
```mermaid
flowchart TD
  A[Gatilho] --> B[Passo determinístico: coletar e validar]
  B --> C{Precisa de linguagem/julgamento?}
  C -- sim --> D[Passo LLM: resumir/classificar/redigir]
  C -- não --> E[Registrar]
  D --> F{Envia ou altera algo?}
  F -- sim --> G[Aprovação humana]
  F -- não --> E
  G --> E
  E --> H[Parada ou próxima checagem]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** <preencha>
- **Parada/escalonamento:** <preencha>
- **Como medir (baseline, meta, fonte):** <preencha>
- **Lacunas e dependências:** <preencha>

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts | <preencha: responsável e apoio> |
| Skills | <preencha> |
| Rotinas | Esta rotina |
| Fluxos | <preencha> |
| Apps | <preencha ou "—"> |
| Dashboards | <preencha ou "—"> |

## Fatos e fontes
- <preencha: o que sustenta esta rotina, com a fonte (insumo, data)>

## Hipóteses
- <preencha ou "nenhuma">

## Lacunas
- <preencha ou "nenhuma">
