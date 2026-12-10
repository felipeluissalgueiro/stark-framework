# Dashboard: <nome>

Dashboard = tela de **leitura** para decisão. O cliente só vê; quem executa é o agente. Se precisar registrar ou editar dados ao longo do tempo, é um app (`templates/apps/`), não um dashboard.

- **ID:** `dash-<slug>`
- **Pergunta de decisão que responde:** <preencha: uma pergunta, ex.: "onde está o gargalo desta semana?">
- **Quem decide com ele (papel):** <preencha>
- **Cadência de uso:** <preencha: diária, semanal, por evento>
- **Processo(s) e Galt(s) ligados:** <preencha>
- **insumos_origem / evidencia:** <preencha>
- **hipotese:** false

## Métricas (no máximo 7)
| Métrica | Definição | Cálculo | Fonte (sistema que o cliente já usa) | Atualização | Linha de base | Meta (insumo \| estimativa) |
|---|---|---|---|---|---|---|
| <preencha> | <preencha> | <preencha> | <preencha> | <preencha> | <só se estiver nos insumos> | <preencha> |

## Narrativa (storytelling de dados)
1. **O que mudou:** <métrica principal e a comparação>
2. **Por quê:** <recorte que explica>
3. **O que fazer:** <ação sugerida, sempre como proposta>

## Regras do system design G4 (obrigatórias)
- Design system `@g4ai/ds` (tokens semânticos, `KpiCard`, `Table`, `StateView`, `Empty`). Ver [`docs/SYSTEM-DESIGN-G4.md`](../../docs/SYSTEM-DESIGN-G4.md).
- Fontes do G4 OS são **só leitura**. Nenhum token ou chave no código.
- Estados obrigatórios: carregando, vazio, erro e fonte indisponível (sem mostrar dados vazios como se fossem zero).
- Dados de exemplo sempre marcados como "Dados de exemplo".

## Fatos e fontes
- <preencha>

## Hipóteses
- <preencha>

## Lacunas
- <preencha>
