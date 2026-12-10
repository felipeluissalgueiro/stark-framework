# 09. Monitor de grupos de mensageria e atrito

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-09` — Monitor de grupos de mensageria e atrito
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE dúvidas e sinais de atrito em grupos de mensageria de clientes passam sem resposta. TEM QUE detectar perguntas sem resposta, atrito e riscos, e alertar o responsável interno. QUANDO chegam mensagens novas ou na checagem periódica.
- **Galt responsável:** [`galt-adocao`](../../galts/adocao.md)
- **Galts de apoio:** [`galt-comunicacao`](../../galts/comunicacao.md)
- **Papel dos Galts:** Adoção como responsável; Comunicação apoia a resposta (sempre rascunho)
- **Dono humano e revisor:** responsável pela relação com o cliente (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- De hora em hora ou por evento, em dias úteis. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Ler mensagens novas só dos grupos autorizados | determinístico | coleta só leitura |
| 2 | Filtrar perguntas sem resposta e contar tempo desde a pergunta | determinístico | filtros e contadores |
| 3 | Classificar tom, urgência e sinal de atrito | LLM | julgamento sobre texto livre |
| 4 | Montar alerta interno com a mensagem e o motivo | LLM | redação |
| 5 | Registrar o alerta para o responsável interno | determinístico | nunca escreve no grupo |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Nunca envia ao grupo. Alerta só para o responsável interno.

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron ou evento: mensagens novas] --> B[Ler grupos autorizados]
  B --> C[Filtrar perguntas sem resposta]
  C --> D{Há candidato?}
  D -- não --> Z[Registrar checagem]
  D -- sim --> E[LLM: classificar tom, urgência e atrito]
  E --> F{Atrito ou risco?}
  F -- não --> Z
  F -- sim --> G[Alerta interno ao responsável]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Toda pergunta sem resposta e todo sinal de atrito do período geraram alerta interno, com a mensagem citada.
- **Parada / escalonamento:** Grupo não autorizado: não ler; fonte indisponível: registrar lacuna; risco alto: escalar ao responsável na hora.
- **Como medir:** Tempo até a primeira resposta a perguntas do cliente; alertas sem tratamento; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-adocao`](../../galts/adocao.md); apoio: [`galt-comunicacao`](../../galts/comunicacao.md) |
| Skills | Detecção de atrito (skill a gerar) |
| Rotinas | Esta rotina (categoria 09) |
| Fluxos de trabalho | Fluxo de tratamento de atrito |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel de atrito e tempo de resposta |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
