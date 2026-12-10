# Processo: Conferência de pedidos (exemplo fictício)

- **ID:** `proc-operacoes-01`
- **Área:** operações
- **Objetivo:** liberar para expedição só pedidos conferidos.
- **Gatilho (o que inicia):** pedido novo no ERP.
- **Fim (o que encerra e quem recebe):** pedido liberado; a expedição recebe.
- **Sistemas usados:** ERP, Planilha de pedidos
- **Cobertura:** parcial
- **insumos_origem:** formulario_processos, onboarding
- **Evidência:** etapas descritas no formulário e confirmadas no onboarding. Dados de exemplo.

## Como funciona hoje
A operação copia cada pedido do ERP para uma planilha e confere item a item antes de liberar.

## Etapas (só as descritas, na ordem)
1. Recebe o pedido no ERP.
2. Copia para a planilha.
3. Confere os itens.
4. Libera para expedição.

## Dores e gargalos citados
- dor-01: conferência manual atrasa a expedição.

## Diagrama (estado atual)
```mermaid
flowchart TD
  A[Pedido novo no ERP] --> B[Copia para a planilha]
  B --> C[Confere os itens]
  C --> D{Confere?}
  D -- sim --> E[Libera para expedição]
  D -- não --> F[Lacuna: tratamento não descrito]
```

## Lacunas
- Tratamento de pedido com divergência não foi descrito.
