# Exemplo 3: pós-reunião (construído)

Instancia a categoria [11. Pós-reunião](../../pacote-generico/11-pos-reuniao.md) no padrão do [`TEMPLATE-ROTINA.md`](../TEMPLATE-ROTINA.md). Exemplo genérico: nenhum dado de cliente real.

## 1. Identidade
- **Nome / ID:** `rotina-exemplo-pos-reuniao`
- **Problema escrito:** HOJE decisões e tarefas de reunião ficam na transcrição e demoram a virar ata e retorno ao cliente. TEM QUE gerar ata, tarefas com dono e rascunho de resumo logo após a reunião, com handoff aceito pelo dono. QUANDO uma reunião termina e a transcrição fica disponível.
- **Galt responsável:** [`galt-documentador`](../../../galts/documentador.md)
- **Galts de apoio:** [`galt-coordenador`](../../../galts/coordenador.md) (recebe o handoff), [`galt-conhecimento`](../../../galts/conhecimento.md) (registra decisões)
- **Dono humano e revisor:** quem conduziu a reunião revisa a ata e aprova o rascunho ao cliente. <preencha: quem, na empresa>

## 2. Gatilho
- Varredor a cada 15 min no horário comercial, em dias úteis, procura reuniões encerradas com transcrição nova; ou evento de reunião encerrada.
- Fuso: `empresa/alcadas.md`. <preencha: ajuste do cliente>

## 3. Passos classificados ([critérios](../DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | Tipo | Por quê | Entrada | Saída |
|---|---|---|---|---|---|
| 1 | Detectar reunião encerrada ainda não processada (chave: id da reunião) | determinístico | status e chave estruturados | lista de reuniões e registro do que já foi processado | reuniões pendentes |
| 2 | Coletar pauta, participantes (por papel) e transcrição | determinístico | coleta só leitura | transcrição, pauta | pacote da reunião |
| 3 | Resumir decisões, pendências e próximos passos, separando fato, relato e decisão | LLM | síntese de texto livre | pacote da reunião | resumo estruturado |
| 4 | Extrair tarefas com dono e prazo **só quando citados**; senão, lacuna | LLM | extração de texto livre | resumo estruturado | lista de tarefas |
| 5 | Montar ata (`reunioes/<data>-ata.md`) e handoff para o dono | LLM | redação | resumo + tarefas | ata e handoff |
| 6 | Montar rascunho de resumo ao cliente e colocar na caixa de saída | LLM + determinístico | redação; depósito sem envio | resumo | rascunho na caixa de saída |
| 7 | Pessoa revisa, aprova, edita ou descarta | humano | efeito externo | rascunho | decisão registrada |
| 8 | Marcar a reunião como processada | determinístico | registro de estado | chave da reunião | registro atualizado |

## 4. Envio e efeitos externos
- Resumo ao cliente: **caixa de saída com aprovação humana** (`empresa/alcadas.md`).
- Handoff interno: segue [`docs/SESSAO.md#handoff`](../../../docs/SESSAO.md); o novo dono aceita antes de agir.
- Timeout após tentativa de envio é resultado desconhecido: reler o destino antes de repetir.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Varredor a cada 15 min] --> B[Reunião encerrada com transcrição nova?]
  B -- não --> Z[Registrar checagem]
  B -- sim --> C[Coletar pauta, participantes e transcrição]
  C --> D[LLM: decisões, pendências e próximos passos]
  D --> E[LLM: tarefas com dono e prazo citados]
  E --> F[Ata e handoff interno]
  E --> G[Rascunho de resumo ao cliente]
  G --> H{Pessoa aprova?}
  H -- sim --> I[Enviar e registrar]
  H -- editar --> G
  H -- não --> J[Descartar e registrar motivo]
  F --> K[Marcar reunião como processada]
  I --> K
  J --> K
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** ata registrada, tarefas com dono (ou lacuna marcada), handoff aceito e rascunho ao cliente aprovado ou descartado.
- **Parada / escalonamento:** transcrição indisponível: registrar lacuna e não gerar ata; decisão ambígua: registrar como relato; 2 rascunhos recusados: escalar ao dono.
- **Como medir:** tempo entre o fim da reunião e a ata; tarefas sem dono; rascunhos aprovados sem edição. Baseline e meta: <preencha>.
- **Lacunas e dependências:** acesso à fonte de transcrições pelo harness (capacidade declarada em `harness/contexto.modelo.yaml`).

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts | Documentador (responsável), Coordenador (handoff), Conhecimento (decisões) |
| Skills | Ata e extração de tarefas (a gerar a partir de `templates/skills/_modelo/SKILL.md`) |
| Rotinas | Esta rotina; categoria 11 do pacote genérico |
| Fluxos | Fluxo pós-reunião: ata → tarefas → handoff → retorno ao cliente (`templates/fluxos/_modelo.md`) |
| Apps | — |
| Dashboards | — (opcional: painel de reuniões sem ata) |

## Fatos e fontes
- Estrutura e passos vêm do pacote genérico do template (categoria 11) e do `TEMPLATE-ROTINA.md`. Não há dado de cliente neste exemplo.

## Hipóteses
- Frequências, limites e horários sugeridos são pontos de partida, a confirmar com o cliente.

## Lacunas
- Fontes reais, dono humano e metas: <preencha>.

## Exemplo de saída (dados de exemplo)
```
Ata — reunião de <cliente>, <data>
Decisões: <decisão citada na transcrição>
Pendências: <pendência> — dono: <papel> — prazo: <citado | lacuna>
Próximos passos: <próximo passo>
Lacunas: prazo da pendência 2 não foi citado.
```
