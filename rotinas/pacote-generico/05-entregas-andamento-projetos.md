# 05. Entregas e andamento de projetos

> Modelo do pacote genérico, reescrito no padrão do [`TEMPLATE-ROTINA.md`](../construcao/TEMPLATE-ROTINA.md). Prompt de referência para o LLM do Framework: [`framework/gerador/prompts/rotinas-fluxos.md`](../../framework/gerador/prompts/rotinas-fluxos.md). Campos `<preencha>` dependem do cliente.

## 1. Identidade
- **Nome / ID:** `rotina-05` — Entregas e andamento de projetos
- **Categoria do template:** rotinas (uma das [seis categorias](../../templates/README.md))
- **Problema escrito:** HOJE atrasos e bloqueios de entregas só aparecem quando alguém pergunta. TEM QUE mostrar atrasos, bloqueios e próximos passos com dono. QUANDO chega a checagem periódica do dia útil.
- **Galt responsável:** [`galt-coordenador`](../../galts/coordenador.md)
- **Galts de apoio:** [`galt-qualidade`](../../galts/qualidade.md)
- **Papel dos Galts:** Coordenador como responsável; Qualidade confere aceite
- **Dono humano e revisor:** responsável pelos projetos (papel). <preencha: quem, na empresa, e em que momento revisa>
- **Tipo geral:** Híbrido (determinístico prepara; LLM classifica/redige)

## 2. Gatilho
- Várias vezes ao dia útil (sugerido: 2 a 3 vezes). Fuso de `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([LLM × determinístico](../construcao/DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | LLM, determinístico ou humano | Por quê |
|---|---|---|---|
| 1 | Consultar o gestor de projetos: entregas, prazos, status e responsáveis | determinístico | consulta estruturada |
| 2 | Calcular atrasos e itens parados há mais de N dias | determinístico | comparação de datas e status |
| 3 | Priorizar atrasos e propor próximos passos e cobranças internas | LLM | julgamento e redação |
| 4 | Registrar o panorama interno; cobranças a terceiros na caixa de saída | determinístico | nunca envia direto |

- **Entradas e fontes da empresa:** <preencha: sistemas que o cliente já usa (`empresa/stack-e-contas.md`)>

## 4. Envio e efeitos externos
- Cobrança a terceiros só com aprovação humana (`empresa/alcadas.md`).

## 5. Fluxograma
```mermaid
flowchart TD
  A[Cron: dia útil] --> B[Consultar gestor de projetos]
  B --> C[Calcular atrasos e itens parados]
  C --> D{Há atraso ou bloqueio novo?}
  D -- não --> Z[Registrar checagem]
  D -- sim --> E[LLM: priorizar e propor próximos passos]
  E --> F{Cobrança a terceiros?}
  F -- sim --> G[Caixa de saída: aprovação humana]
  F -- não --> H[Registrar panorama interno]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** Todo atraso ou bloqueio do período está listado com dono e próximo passo proposto.
- **Parada / escalonamento:** Gestor de projetos indisponível: registrar lacuna; item sem dono: escalar ao responsável pelos projetos.
- **Como medir:** Atrasos detectados antes do prazo × depois; baseline e meta: <preencha>. N do passo 2: <preencha>.

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts (personas) | Responsável: [`galt-coordenador`](../../galts/coordenador.md); apoio: [`galt-qualidade`](../../galts/qualidade.md) |
| Skills | Acompanhamento de entregas (skill a gerar) |
| Rotinas | Esta rotina (categoria 05) |
| Fluxos de trabalho | Fluxo de entrega (planejar → executar → revisar → entregar) |
| Apps | — (rotina não exige registro compartilhado por si; se exigir, ver [`templates/apps/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md)) |
| Dashboards | Painel de andamento de projetos |

## Fatos e fontes
- Conteúdo genérico do pacote de rotinas do template (PR #1) e do TEMPLATE-ROTINA.

## Hipóteses
- Frequências sugeridas (ex.: intervalos de checagem) são ponto de partida, a confirmar com o cliente.

## Lacunas
- Fontes de dados, horários, donos e metas da empresa: <preencha>.
