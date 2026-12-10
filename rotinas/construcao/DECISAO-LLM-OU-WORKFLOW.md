# LLM ou workflow determinístico?

```mermaid
flowchart TD
  A[Passo da rotina] --> B{Existe regra fixa e dado estruturado?}
  B -- sim --> C[Workflow determinístico]
  B -- não --> D{Envolve texto livre, tom ou julgamento?}
  D -- sim --> E[LLM com revisão humana]
  D -- não --> F[Reavaliar: talvez falte definir a regra]
  C --> G{O resultado precisa ser explicado ou redigido?}
  G -- sim --> H[Híbrido: determinístico calcula, LLM explica]
  G -- não --> I[Fica determinístico]
  E --> J{Efeito externo?}
  H --> J
  J -- sim --> K[Caixa de saída com aprovação]
  J -- não --> L[Registrar]
```

Boas práticas: scripts e filtros para o que é verificável; LLM para o que é linguagem; toda saída com efeito externo vira rascunho; registre o que foi executado e por quê.
