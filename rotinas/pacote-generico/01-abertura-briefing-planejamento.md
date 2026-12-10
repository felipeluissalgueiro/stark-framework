# 01. Abertura, briefing e planejamento do dia/semana

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-01` — Abertura, briefing e planejamento do dia/semana
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE o início do dia/semana gasta tempo juntando agenda, pendências e prioridades de fontes diferentes. TEM QUE sair um briefing curto em tópicos e o plano do dia/semana. QUANDO chega o início do expediente (ou a véspera), sem depender de alguém juntar tudo à mão.
- **Galt responsável:** [`galt-coordenador`](../../galts/coordenador.md)
- **Galts de apoio:** [`galt-conhecimento`](../../galts/conhecimento.md)
- **Papel dos Galts:** Coordenador (líder) como responsável
- **Dono humano e revisor:** quem executa o dia (papel) — revisão pelo próprio dono. <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Cron em dias úteis, início do expediente; versão semanal na segunda-feira. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Coletar agenda do dia/semana, pendências abertas e registros do dia anterior | determinístico | consulta estruturada a fontes com data e status |
| 2 | Deduplicar pendências e marcar prazos vencidos ou do dia | determinístico | comparação de datas e chaves |
| 3 | Priorizar o que entra no plano, com a justificativa em uma linha | LLM | julgamento sobre prioridade e contexto |
| 4 | Redigir o briefing curto em tópicos: agenda, prioridades, bloqueios, próximo passo | LLM | redação |
| 5 | Registrar o briefing na pasta de trabalho/registro interno | determinístico | gravação sem efeito externo |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Não envia a terceiros. Se o briefing for para outra pessoa do time, fica como rascunho até o dono liberar (`empresa/alcadas.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron: início do expediente em dia útil] --> B[Coletar agenda, pendências e registros anteriores]
  B --> C[Deduplicar e marcar prazos]
  C --> D{Há algo a planejar?}
  D -- não --> Z[Registrar: dia sem pendências]
  D -- sim --> E[LLM: priorizar com justificativa]
  E --> F[LLM: briefing curto em tópicos]
  F --> G[Registrar briefing e plano]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** O plano do dia/semana existe, com cada prioridade ligada à fonte (agenda, pendência ou registro).
- **Parada / escalonamento:** Fonte da agenda ou das pendências indisponível: entregar o que houver e registrar a lacuna; conflito entre fontes: escalar ao dono humano.
- **Como medir:** Tempo até o briefing ficar pronto; número de prioridades sem fonte; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-coordenador`](../../galts/coordenador.md); apoio: [`galt-conhecimento`](../../galts/conhecimento.md) |
| Skills | Briefing e priorização (skill a gerar a partir de `templates/skills/_modelo/SKILL.md`) |
| Rotinas | Esta rotina (categoria 01) |
| Fluxos de trabalho | Fluxo de abertura do dia, se houver handoff para outros Galts |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel de prioridades do dia, só leitura |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
