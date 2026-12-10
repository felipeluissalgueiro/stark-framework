# 07. Memória, backup e aprendizados

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-07` — Memória, backup e aprendizados
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE decisões e aprendizados ficam em conversas soltas e se perdem. TEM QUE consolidar o que foi feito, decidido e aprendido, com backup do registro. QUANDO chega o fechamento diário ou semanal.
- **Galt responsável:** [`galt-conhecimento`](../../galts/conhecimento.md)
- **Galts de apoio:** [`galt-documentador`](../../galts/documentador.md)
- **Papel dos Galts:** Conhecimento como responsável
- **Dono humano e revisor:** dono da memória do cliente (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Fechamento diário e semanal, em dias úteis. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Listar sessões, checkpoints e decisões do período | determinístico | consulta ao registro de sessão (`docs/SESSAO.md`) |
| 2 | Fazer backup do registro interno | determinístico | cópia verificável |
| 3 | Conferir o backup por releitura | determinístico | comparação de integridade |
| 4 | Extrair decisões e aprendizados, com fonte | LLM | síntese de texto livre |
| 5 | Gravar um registro consolidado (não um por passo) | determinístico | gravação interna |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Grava em memória/registro interno. Não grava vida pessoal nem dados de outro contexto.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Fechamento diário/semanal] --> B[Listar sessões, checkpoints e decisões]
  B --> C[Backup do registro interno]
  C --> D{Backup confere?}
  D -- não --> E[Parar e escalar]
  D -- sim --> F[LLM: extrair decisões e aprendizados]
  F --> G[Gravar registro consolidado]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Backup conferido e registro consolidado do período com decisões e aprendizados, cada um com fonte.
- **Parada / escalonamento:** Backup não confere: parar e escalar; nada novo no período: registrar e encerrar sem criar registro vazio.
- **Como medir:** Fechamentos sem registro consolidado; falhas de backup; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-conhecimento`](../../galts/conhecimento.md); apoio: [`galt-documentador`](../../galts/documentador.md) |
| Skills | Consolidação de aprendizados (skill a gerar) |
| Rotinas | Esta rotina (categoria 07) |
| Fluxos de trabalho | Fluxo de fechamento de sessão |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | — |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
