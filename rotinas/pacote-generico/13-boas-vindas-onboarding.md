# 13. Boas-vindas e onboarding

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-13` — Boas-vindas e onboarding
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE as boas-vindas e os próximos passos do onboarding saem com atraso ou diferentes de um cliente para outro. TEM QUE preparar a mensagem de boas-vindas e os próximos passos logo após o onboarding. QUANDO o cliente conclui o onboarding.
- **Galt responsável:** [`galt-adocao`](../../galts/adocao.md)
- **Galts de apoio:** [`galt-comunicacao`](../../galts/comunicacao.md)
- **Papel dos Galts:** Adoção como responsável
- **Dono humano e revisor:** responsável pelo onboarding (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Evento: onboarding concluído. Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Detectar o evento de onboarding concluído | determinístico | evento estruturado |
| 2 | Coletar dados do cliente e do projeto a partir de `empresa/` | determinístico | campos estruturados |
| 3 | Preencher o template fixo de boas-vindas | determinístico | template |
| 4 | Personalizar com o que foi combinado no onboarding, sem inventar | LLM | redação com tom de `empresa/cultura-e-tom.md` |
| 5 | Colocar na caixa de saída | determinístico | nunca envia direto |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- **Aprovação humana antes do envio** (`empresa/alcadas.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Evento: onboarding concluído] --> B[Coletar dados do cliente e do projeto]
  B --> C[Preencher template fixo]
  C --> D[LLM: personalizar com o combinado]
  D --> E[Caixa de saída]
  E --> F{Pessoa aprova?}
  F -- sim --> G[Enviar e registrar]
  F -- não --> H[Ajustar ou descartar]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Mensagem de boas-vindas com próximos passos combinados, aprovada ou com motivo de recusa registrado.
- **Parada / escalonamento:** Dados do onboarding incompletos: rascunho com lacunas marcadas; não inventar próximos passos.
- **Como medir:** Tempo entre onboarding concluído e boas-vindas enviadas; baseline e meta: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-adocao`](../../galts/adocao.md); apoio: [`galt-comunicacao`](../../galts/comunicacao.md) |
| Skills | Boas-vindas personalizadas (skill a gerar) |
| Rotinas | Esta rotina (categoria 13) |
| Fluxos de trabalho | Fluxo de onboarding (boas-vindas → próximos passos → primeira entrega) |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | — |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
