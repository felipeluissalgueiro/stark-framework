# 08. Resumos e fechamento semanal

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-08` — Resumos e fechamento semanal
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE o resumo da semana é montado à mão a partir de vários registros. TEM QUE sair um resumo executivo curto: o que andou, o que travou, decisões e próximo passo. QUANDO chega o fim da semana.
- **Galt responsável:** [`galt-documentador`](../../galts/documentador.md)
- **Galts de apoio:** [`galt-coordenador`](../../galts/coordenador.md)
- **Papel dos Galts:** Documentador como responsável
- **Dono humano e revisor:** quem apresenta o fechamento (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Semanal, no último dia útil. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Coletar registros da semana (rotinas, sessões, entregas, reuniões) | determinístico | consulta estruturada |
| 2 | Contar indicadores da semana (entregas, atrasos, pendências) | determinístico | contagem |
| 3 | Redigir o resumo executivo: o que mudou, por quê, o que fazer | LLM | narrativa sobre dados já coletados |
| 4 | Colocar o resumo para revisão humana antes de circular | determinístico | caixa de saída interna |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Revisão humana antes de circular. Envio a cliente/terceiros só com aprovação (`empresa/alcadas.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Último dia útil da semana] --> B[Coletar registros da semana]
  B --> C[Contar indicadores]
  C --> D[LLM: resumo executivo]
  D --> E{Pessoa revisa e aprova?}
  E -- sim --> F[Circular no público aprovado]
  E -- não --> G[Ajustar ou arquivar]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Resumo semanal revisado, com cada afirmação ligada a um registro da semana.
- **Parada / escalonamento:** Sem registros da semana: não inventar; registrar lacuna.
- **Como medir:** Resumos entregues no prazo; afirmações sem fonte; baseline e meta: <preencha>

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-documentador`](../../galts/documentador.md); apoio: [`galt-coordenador`](../../galts/coordenador.md) |
| Skills | Resumo executivo semanal (skill a gerar) |
| Rotinas | Esta rotina (categoria 08) |
| Fluxos de trabalho | Fluxo de fechamento semanal |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel semanal de indicadores |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
