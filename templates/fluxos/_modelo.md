# Fluxo de trabalho: <nome>

Fluxo = sequência de etapas que atravessa Galts, skills, rotinas, apps ou pessoas, com handoffs e gates. Diferente da rotina (que é um disparo recorrente de um Galt), o fluxo descreve **o caminho do trabalho de ponta a ponta**.

- **ID:** `fluxo-<slug>`
- **Objetivo:** <preencha>
- **Processo(s) do cliente que apoia:** <preencha: ids em `processos/`>
- **Gatilho de início:** <preencha>
- **Fim (o que encerra e quem recebe):** <preencha>
- **Dono humano:** <preencha: papel, não nome, se não for preciso>
- **insumos_origem / evidencia:** <preencha>
- **hipotese:** false

## Etapas
| # | Etapa | Executor (Galt, skill, rotina, app ou pessoa) | Entrada | Saída | Gate / revisão humana |
|---|---|---|---|---|---|
| 1 | <preencha> | <preencha> | <preencha> | <preencha> | <preencha> |

## Handoffs
Cada troca de dono registra: de quem, para quem, o que foi entregue, evidência e próximo passo (ver [`docs/SESSAO.md`](../../docs/SESSAO.md#handoff)).

## Diagrama
```mermaid
flowchart LR
  A[Gatilho] --> B[Etapa 1]
  B --> C{Gate}
  C -- ok --> D[Etapa 2]
  C -- não --> E[Volta ou escala]
  D --> F[Fim]
```

## Parada e escalonamento
<preencha: quando o fluxo para e para quem escala>

## Fatos e fontes
- <preencha>

## Hipóteses
- <preencha>

## Lacunas
- <preencha>
