# O que são Galts

**Galt** = agente com um **caso recorrente** definido. Cada Galt declara:

| Campo | Pergunta |
|---|---|
| Caso recorrente | O que acontece repetidamente e justifica um agente? |
| Acionamento | Cron, evento, pedido humano? |
| Entrada | Que dados/arquivos/mensagens consome? De onde? |
| Resultado | O que entrega e onde registra? |
| Responde a | A quem responde (Galt líder, ou a instância que decide, ex.: Diretoria)? |
| Revisão humana | Quem confere e em que momento? |
| Parada | Quando para ou escala para uma pessoa? |
| Limites | O que nunca faz (enviar, apagar, pagar...). |
| insumos_origem / evidência | Que insumo (venda, onboarding, aprofundamento, process_ai, formulário, entrevista) sustenta o Galt, e o resumo da evidência? |

Os 12 modelos de `galts/` são adaptados a cada cliente: não há pasta separada. No cliente, a convenção é 1 Galt líder + 1 por departamento (ver `galts/README.md`).

No framework pessoal que originou este template, esses contratos eram **personas** (mandato, entrega, limites). Aqui são genéricos: preencha `empresa/` e personalize cada Galt para a empresa.

> **Grafia decidida (D-01, 08/12/2026):** o termo correto é **Galt** (singular) e **Galts** (plural). Não usar GAU nem GAUT. Registro em [`DECISOES-EM-ABERTO.md`](DECISOES-EM-ABERTO.md).
