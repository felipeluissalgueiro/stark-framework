# Prompt: dashboards

Aplique [`base.md`](base.md).

- Dashboard = tela **só de leitura** para uma pergunta de decisão. O cliente só vê; quem executa é o agente.
- Preencha [`templates/dashboards/_modelo.md`](../../../templates/dashboards/_modelo.md): pergunta de decisão, quem decide, cadência, até 7 métricas (definição, cálculo, fonte em `empresa.sistemas_cliente`, atualização, linha de base só se estiver nos insumos, meta como insumo ou estimativa) e a narrativa em 3 passos (o que mudou, por quê, o que fazer).
- Segue o [system design do G4](../../../docs/SYSTEM-DESIGN-G4.md): `@g4ai/ds`, fontes só leitura, estados de carregando, vazio, erro e fonte indisponível.
- Métrica sem fonte no cliente vira lacuna; não invente fonte.
