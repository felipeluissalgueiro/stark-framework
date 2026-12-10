# 06. Planilhas e espelhos

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-06` — Planilhas e espelhos
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE a mesma informação vive em duas planilhas ou bases e diverge sem ninguém notar. TEM QUE apontar as diferenças e propor o ajuste. QUANDO chega a checagem programada.
- **Galt responsável:** [`galt-qualidade`](../../galts/qualidade.md)
- **Galts de apoio:** [`galt-conhecimento`](../../galts/conhecimento.md)
- **Papel dos Galts:** Qualidade como responsável
- **Dono humano e revisor:** dono das planilhas/bases (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Determinístico

## 2. Gatilho
- Duas vezes ao dia útil, ou por evento de alteração. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Ler a fonte e o espelho (só leitura) | determinístico | dados estruturados |
| 2 | Comparar por chave e listar diferenças (faltando, sobrando, divergente) | determinístico | comparação exata |
| 3 | Classificar diferenças por tipo e impacto | determinístico | regras fixas de classificação |
| 4 | Montar proposta de ajuste com a diferença e a origem | determinístico | relatório estruturado; LLM só se precisar explicar em texto |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Propõe, nunca altera sozinho. Alteração na fonte ou no espelho só com aprovação do dono (`empresa/alcadas.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron: duas vezes ao dia útil] --> B[Ler fonte e espelho]
  B --> C[Comparar por chave]
  C --> D{Há diferença?}
  D -- não --> Z[Registrar: espelho em dia]
  D -- sim --> E[Classificar por tipo e impacto]
  E --> F[Proposta de ajuste]
  F --> G{Dono aprova?}
  G -- sim --> H[Aplicar e registrar]
  G -- não --> I[Manter e registrar motivo]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** A comparação rodou e cada diferença tem tipo, impacto e proposta de ajuste.
- **Parada / escalonamento:** Chave ausente ou duplicada que impede comparar: parar e escalar; fonte indisponível: registrar lacuna.
- **Como medir:** Diferenças abertas entre fonte e espelho; tempo até resolver; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-qualidade`](../../galts/qualidade.md); apoio: [`galt-conhecimento`](../../galts/conhecimento.md) |
| Skills | Conferência de espelhos (skill a gerar, determinística) |
| Rotinas | Esta rotina (categoria 06) |
| Fluxos de trabalho | — |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel de divergências entre fontes |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
