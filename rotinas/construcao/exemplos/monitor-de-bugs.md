# Exemplo 2: monitor de bugs (construído)

Instancia a categoria [14. Suporte e monitor de bugs](../../pacote-generico/14-suporte-monitor-de-bugs.md) no padrão do [`TEMPLATE-ROTINA.md`](../TEMPLATE-ROTINA.md). Exemplo genérico: nenhum dado de cliente real.

## 1. Identidade
- **Nome / ID:** `rotina-exemplo-monitor-de-bugs`
- **Problema escrito:** HOJE bugs relatados em vários canais chegam duplicados e sem dono. TEM QUE consolidar, deduplicar e classificar os relatos, com relatório curto em tópicos para o responsável. QUANDO chega a checagem periódica em horário comercial.
- **Galt responsável:** [`galt-qualidade`](../../../galts/qualidade.md)
- **Galts de apoio:** [`galt-documentador`](../../../galts/documentador.md) (registra o relatório e o histórico)
- **Dono humano e revisor:** responsável pelo suporte publica ou cobra a partir do relatório. <preencha: quem, na empresa>
- **Tipo geral:** híbrido (determinístico coleta e deduplica; LLM classifica e redige)

## 2. Gatilho
- A cada 30 min no horário comercial, em dias úteis. Fuso: `empresa/alcadas.md`.
- Ajuste do cliente: <preencha: horário, dias e frequência>

## 3. Passos classificados ([critérios](../DECISAO-LLM-OU-WORKFLOW.md))
| # | Passo | Tipo | Por quê | Entrada | Saída |
|---|---|---|---|---|---|
| 1 | Coletar relatos novos (suporte, mensageria, gestor de tarefas) | determinístico | coleta só leitura | fontes autorizadas | relatos novos |
| 2 | Deduplicar por chave (fonte + id + revisão) e comparar com bugs abertos | determinístico | comparação de chaves | relatos novos e lista de bugs abertos | novos, alterados e duplicados |
| 3 | Classificar severidade e hipótese de causa | LLM | julgamento sobre texto livre | bugs novos ou alterados | classificação |
| 4 | Redigir relatório curto em tópicos e cobranças propostas | LLM | redação | classificação | relatório |
| 5 | Colocar o relatório na caixa de saída | determinístico | nunca publica direto | relatório | item na caixa de saída |
| 6 | Responsável publica, cobra ou descarta | humano | efeito externo | relatório | decisão registrada |

## 4. Envio e efeitos externos
- Publicar ou cobrar fora da equipe: **caixa de saída com aprovação humana** (`empresa/alcadas.md`).
- Relatório interno sem efeito externo pode ser entregue ao responsável direto, conforme a alçada definida em `empresa/alcadas.md`.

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
  H -- sim --> I[Publicar ou cobrar e registrar]
  H -- não --> J[Descartar e registrar motivo]
```

## 6. Critérios de pronto, parada e medida
- **Pronto quando:** todo relato novo do período está deduplicado, classificado e no relatório, ou registrado como duplicado.
- **Parada / escalonamento:** sem novidades = silêncio (não enviar relatório vazio); canal indisponível: registrar lacuna; severidade alta: escalar ao responsável na hora.
- **Como medir:** relatos duplicados no relatório; tempo até o bug ter dono; bugs sem dono. Baseline e meta: <preencha>.
- **Lacunas e dependências:** acesso de leitura às fontes de relatos pelo harness (capacidade declarada em `harness/contexto.modelo.yaml`).

## 7. Ligações com as seis categorias
| Categoria | Ligação |
|---|---|
| Galts | Qualidade (responsável), Documentador (registro) |
| Skills | Triagem e deduplicação de bugs (a gerar a partir de `templates/skills/_modelo/SKILL.md`) |
| Rotinas | Esta rotina; categoria 14 do pacote genérico |
| Fluxos | Fluxo de triagem: relato → classificação → dono → correção (`templates/fluxos/_modelo.md`) |
| Apps | — (se o time precisar de quadro compartilhado de bugs com status e histórico, isso vira app) |
| Dashboards | — (opcional: bugs abertos por severidade) |

## Fatos e fontes
- Estrutura e passos vêm do pacote genérico do template (categoria 14) e do `TEMPLATE-ROTINA.md`. Não há dado de cliente neste exemplo.

## Hipóteses
- Intervalo de 30 min e a chave de deduplicação (fonte + id + revisão) são pontos de partida, a confirmar com o cliente.

## Lacunas
- Fontes reais de relatos, dono humano, escala de severidade e metas: <preencha>.

## Exemplo de saída (dados de exemplo)
```
Bugs — checagem de <data> <hora>
Novos: <n> | Alterados: <n> | Duplicados descartados: <n>
- <id>: severidade <alta | média | baixa>; hipótese de causa: <hipótese, marcada como hipótese>
Lacunas: dono não definido para <id>.
```
