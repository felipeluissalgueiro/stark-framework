# 11. Pós-reunião (varredura, resumo e handoff)

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-11` — Pós-reunião (varredura, resumo e handoff)
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE o que foi decidido em reunião demora a virar ata, tarefa e retorno ao cliente. TEM QUE gerar ata, tarefas e rascunho de resumo logo depois da reunião, com handoff para o dono. QUANDO uma reunião termina.
- **Galt responsável:** [`galt-documentador`](../../galts/documentador.md)
- **Galts de apoio:** [`galt-coordenador`](../../galts/coordenador.md), [`galt-conhecimento`](../../galts/conhecimento.md)
- **Papel dos Galts:** Documentador como responsável; Coordenador recebe o handoff
- **Dono humano e revisor:** quem conduziu a reunião (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Varredor em intervalo curto no horário comercial (sugerido: 15 min) + evento de reunião encerrada. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Detectar reunião encerrada com transcrição disponível | determinístico | varredor por status |
| 2 | Coletar pauta, participantes (por papel) e transcrição | determinístico | coleta só leitura |
| 3 | Resumir decisões, pendências e próximos passos, separando fato e relato | LLM | síntese de texto livre |
| 4 | Extrair tarefas com dono e prazo, só quando citados | LLM | extração; sem prazo citado = lacuna |
| 5 | Montar handoff para o dono e rascunho de resumo ao cliente | LLM | redação |
| 6 | Colocar o rascunho ao cliente na caixa de saída | determinístico | nunca envia direto |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Envio ao cliente só com aprovação humana (`empresa/alcadas.md`). Handoff interno segue `docs/SESSAO.md#handoff`.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Varredor: reunião encerrada] --> B[Coletar pauta, participantes e transcrição]
  B --> C{Transcrição disponível?}
  C -- não --> L[Registrar lacuna]
  C -- sim --> D[LLM: decisões, pendências, próximos passos]
  D --> E[LLM: tarefas com dono e prazo citados]
  E --> F[Handoff interno ao dono]
  E --> G[Rascunho de resumo ao cliente]
  G --> H{Pessoa aprova?}
  H -- sim --> I[Enviar e registrar]
  H -- não --> J[Descartar e registrar]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Ata registrada, tarefas com dono, handoff aceito pelo dono e rascunho ao cliente na caixa de saída (quando aplicável).
- **Parada / escalonamento:** Transcrição indisponível: registrar lacuna; decisão ambígua: marcar como relato, não como decisão.
- **Como medir:** Tempo entre fim da reunião e ata; tarefas sem dono; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-documentador`](../../galts/documentador.md); apoio: [`galt-coordenador`](../../galts/coordenador.md), [`galt-conhecimento`](../../galts/conhecimento.md) |
| Skills | Ata e extração de tarefas (skill a gerar) |
| Rotinas | Esta rotina (categoria 11) |
| Fluxos de trabalho | Fluxo pós-reunião (ata → tarefas → handoff → retorno ao cliente) |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | — |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
