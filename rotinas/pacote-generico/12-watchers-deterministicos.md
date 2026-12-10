# 12. Watchers determinísticos

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-12` — Watchers determinísticos
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE falhas de serviço, filas paradas ou arquivos que não chegaram só são percebidos quando alguém reclama. TEM QUE detectar a mudança por regra fixa e avisar o orquestrador. QUANDO o cron ou o evento dispara.
- **Galt responsável:** [`galt-qualidade`](../../galts/qualidade.md)
- **Galts de apoio:** [`galt-seguranca-dados`](../../galts/seguranca-dados.md)
- **Papel dos Galts:** Qualidade como responsável
- **Dono humano e revisor:** dono do serviço/fonte monitorada (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Determinístico

## 2. Gatilho
- Cron em servidor ou evento, em dias úteis (ou 24×7 se a fonte exigir, com decisão registrada). Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Ler a fonte monitorada (saúde de serviço, fila, arquivo esperado) | determinístico | leitura estruturada |
| 2 | Aplicar a regra: limiar, ausência, atraso | determinístico | regra fixa e verificável |
| 3 | Deduplicar alertas repetidos da mesma causa | determinístico | chave da causa |
| 4 | Emitir aviso estruturado ao orquestrador ou registrar silêncio | determinístico | sem LLM |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Não envia a terceiros; aviso interno ao orquestrador.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron ou evento] --> B[Ler fonte monitorada]
  B --> C{Regra violada?}
  C -- não --> Z[Registrar silêncio]
  C -- sim --> D{Alerta já emitido para esta causa?}
  D -- sim --> Z
  D -- não --> E[Aviso estruturado ao orquestrador]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Cada checagem registrou o resultado, e cada violação nova gerou um único aviso.
- **Parada / escalonamento:** Fonte indisponível por N checagens seguidas: escalar ao dono; regra indefinida: não alertar, registrar lacuna.
- **Como medir:** Tempo entre violação e aviso; alertas repetidos da mesma causa; baseline e meta: <preencha>. N: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-qualidade`](../../galts/qualidade.md); apoio: [`galt-seguranca-dados`](../../galts/seguranca-dados.md) |
| Skills | Checagem determinística (skill a gerar) |
| Rotinas | Esta rotina (categoria 12) |
| Fluxos de trabalho | — |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel de saúde das fontes monitoradas |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
