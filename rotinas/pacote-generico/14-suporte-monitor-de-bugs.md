# 14. Suporte e monitor de bugs

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-14` — Suporte e monitor de bugs
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE bugs e chamados chegam por vários canais, duplicados e sem dono. TEM QUE consolidar, deduplicar e classificar, com relatório curto para o responsável. QUANDO chega a checagem periódica ou o levantamento diário.
- **Galt responsável:** [`galt-qualidade`](../../galts/qualidade.md)
- **Galts de apoio:** [`galt-documentador`](../../galts/documentador.md)
- **Papel dos Galts:** Qualidade como responsável; Documentador registra
- **Dono humano e revisor:** responsável pelo suporte (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- A cada 30 min no horário comercial + levantamento diário, em dias úteis. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Coletar relatos novos (suporte, mensageria, gestor de tarefas) | determinístico | coleta só leitura |
| 2 | Deduplicar por chave (fonte + id + revisão) e comparar com bugs abertos | determinístico | comparação de chaves |
| 3 | Classificar severidade e hipótese de causa | LLM | julgamento |
| 4 | Redigir relatório curto em tópicos e cobranças propostas | LLM | redação |
| 5 | Colocar na caixa de saída para o responsável publicar/cobrar | determinístico | nunca publica direto |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Publicação por responsável humano (`empresa/alcadas.md`). Exemplo completo: [`../construcao/exemplos/monitor-de-bugs.md`](../construcao/exemplos/monitor-de-bugs.md).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron a cada 30 min] --> B[Coletar relatos novos]
  B --> C[Deduplicar e comparar com bugs abertos]
  C --> D{Há bug novo ou mudança?}
  D -- não --> Z[Silêncio: registrar checagem]
  D -- sim --> E[LLM: severidade e hipótese]
  E --> F[LLM: relatório em tópicos]
  F --> G[Caixa de saída]
  G --> H{Responsável aprova?}
  H -- sim --> I[Publicar/cobrar e registrar]
  H -- não --> J[Descartar e registrar]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Todo relato novo do período está deduplicado, classificado e no relatório, ou registrado como duplicado.
- **Parada / escalonamento:** Sem novidades = silêncio (não enviar relatório vazio); canal indisponível: registrar lacuna.
- **Como medir:** Relatos duplicados no relatório; tempo até o bug ter dono; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-qualidade`](../../galts/qualidade.md); apoio: [`galt-documentador`](../../galts/documentador.md) |
| Skills | Triagem e deduplicação de bugs (skill a gerar) |
| Rotinas | Esta rotina (categoria 14) |
| Fluxos de trabalho | Fluxo de triagem de bugs (relato → classificação → dono → correção) |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel de bugs abertos por severidade |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
