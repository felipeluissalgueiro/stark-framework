# 03. Comunicação e caixa de entrada

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-03` — Comunicação e caixa de entrada
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE a caixa de entrada mistura pedidos, informativos e pendências, e o que importa fica sem resposta. TEM QUE triar, destacar o que pede ação e sugerir resposta. QUANDO chegam mensagens novas e na limpeza semanal.
- **Galt responsável:** [`galt-comunicacao`](../../galts/comunicacao.md)
- **Galts de apoio:** [`galt-coordenador`](../../galts/coordenador.md)
- **Papel dos Galts:** Comunicação como responsável; Coordenador recebe bloqueios
- **Dono humano e revisor:** dono da caixa de entrada (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- De hora em hora no horário comercial, em dias úteis; limpeza semanal. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Coletar mensagens novas (e-mail e mensagens internas autorizadas) | determinístico | coleta por conector, só leitura |
| 2 | Triar por regras: remetente conhecido, palavras de pedido, prazo, anexo | determinístico | filtros e contadores |
| 3 | Resumir cada grupo e classificar urgência/tom | LLM | texto livre |
| 4 | Sugerir resposta para o que pede ação, citando a mensagem original | LLM | redação |
| 5 | Colocar sugestões na caixa de saída e registrar a triagem | determinístico | nunca envia direto |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Rascunho; sem envio automático. Timeout após tentativa de envio é resultado desconhecido: reler o destino antes de repetir (`docs/SESSAO.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron: horário comercial] --> B[Coletar mensagens novas]
  B --> C[Triar por regras]
  C --> D{Pede ação?}
  D -- não --> E[Registrar: informativo]
  D -- sim --> F[LLM: resumir e classificar urgência]
  F --> G[LLM: sugerir resposta citando a mensagem]
  G --> H[Caixa de saída]
  H --> I{Pessoa aprova?}
  I -- sim --> J[Enviar e registrar]
  I -- não --> K[Descartar e registrar]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Toda mensagem nova foi classificada, e cada pedido de ação tem sugestão de resposta ou dono definido.
- **Parada / escalonamento:** Conector indisponível: registrar lacuna; mensagem ambígua sobre destinatário ou público: escalar ao dono.
- **Como medir:** Mensagens que pedem ação e ficaram sem resposta no prazo; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-comunicacao`](../../galts/comunicacao.md); apoio: [`galt-coordenador`](../../galts/coordenador.md) |
| Skills | Triagem e resposta a pedidos (skill a gerar) |
| Rotinas | Esta rotina (categoria 03) |
| Fluxos de trabalho | Fluxo de atendimento de pedidos por mensagem |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | — |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
