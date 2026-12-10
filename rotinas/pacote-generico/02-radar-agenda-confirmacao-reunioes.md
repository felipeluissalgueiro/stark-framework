# 02. Radar de agenda e confirmação de reuniões

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-02` — Radar de agenda e confirmação de reuniões
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE reuniões mudam (horário, participantes, cancelamento) e confirmações dependem de alguém lembrar. TEM QUE detectar as mudanças e preparar a confirmação antes da reunião. QUANDO a agenda muda ou chega a manhã do dia das reuniões.
- **Galt responsável:** [`galt-coordenador`](../../galts/coordenador.md)
- **Galts de apoio:** [`galt-comunicacao`](../../galts/comunicacao.md)
- **Papel dos Galts:** Coordenador detecta; Comunicação redige a confirmação
- **Dono humano e revisor:** quem cuida da agenda (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Watcher em intervalo curto no horário comercial (sugerido: 30 min) + confirmação diária pela manhã. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Ler a agenda e comparar com a última leitura (criadas, alteradas, canceladas) | determinístico | comparação de eventos por id e horário |
| 2 | Filtrar reuniões que precisam de confirmação ou preparação | determinístico | regra de antecedência e tipo de reunião |
| 3 | Juntar o contexto da reunião (pauta, participantes por papel) | determinístico | dados estruturados |
| 4 | Redigir rascunho de confirmação e alertas internos | LLM | redação com tom de `empresa/cultura-e-tom.md` |
| 5 | Colocar rascunhos na caixa de saída | determinístico | nunca envia direto |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Rascunho; confirmação a participantes externos só com aprovação humana (`empresa/alcadas.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Watcher da agenda] --> B[Comparar com a última leitura]
  B --> C{Mudança ou reunião a confirmar?}
  C -- não --> Z[Registrar checagem]
  C -- sim --> D[Juntar contexto da reunião]
  D --> E[LLM: rascunho de confirmação ou alerta]
  E --> F[Caixa de saída]
  F --> G{Pessoa aprova?}
  G -- sim --> H[Enviar e registrar]
  G -- não --> I[Descartar e registrar motivo]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Toda mudança de agenda do dia foi detectada e cada confirmação necessária tem rascunho na caixa de saída.
- **Parada / escalonamento:** Agenda indisponível: registrar lacuna; 2 rascunhos recusados para o mesmo destinatário: parar e escalar.
- **Como medir:** Reuniões sem confirmação antes do início; tempo entre mudança e alerta; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-coordenador`](../../galts/coordenador.md); apoio: [`galt-comunicacao`](../../galts/comunicacao.md) |
| Skills | Preparação de pauta e confirmação (skill a gerar) |
| Rotinas | Esta rotina (categoria 02) |
| Fluxos de trabalho | Fluxo de preparação de reunião (pauta → confirmação → reunião) |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | — |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
