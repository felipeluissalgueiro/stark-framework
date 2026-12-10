# Framework: abertura, geração e entrega

O **LLM do Framework** é quem gera a solução do cliente. Ele roda no harness escolhido (ver [`docs/HARNESS.md`](../docs/HARNESS.md)), lê os insumos do cliente (a Factory é fonte opcional, ver [`INSUMOS.md`](INSUMOS.md)) e gera em cima dos [templates](../templates/README.md).

| Arquivo | Para quê |
|---|---|
| [`../onboarding/ROTEIRO.md`](../onboarding/ROTEIRO.md) | Roteiro guiado que o agente segue ao abrir o repo: 13 passos, uma pergunta por turno, estado salvo (`scripts/proximo_passo.py`) |
| [`ABERTURA.md`](ABERTURA.md) | Primeira coisa que o agente faz: perguntar o modo (completo ou guiado); só depois levantar insumos |
| [`INSUMOS.md`](INSUMOS.md) | De onde vêm os insumos: documentos do cliente, com a Factory como fonte opcional |
| [`metodo/`](metodo/METODO-SKILL-GALT-APP.md) | Método de decisão skill × Galt × app (menor solução primeiro) |
| [`COBERTURA.md`](COBERTURA.md) | Lista das áreas que precisam ser cobertas antes de criar o repositório |
| [`checkpoint-repositorio.md`](checkpoint-repositorio.md) | Checkpoint uniforme: só cria o repositório do cliente com confirmação explícita |
| [`gerador/`](gerador/README.md) | Prompts de geração por categoria, com as regras anti-AI-slop |

```mermaid
flowchart LR
  A[Abertura: pergunta o modo] --> B{Modo}
  B -- completo --> C[Gera todas as áreas de uma vez]
  B -- guiado --> D[Etapa por etapa, uma decisão por turno]
  F[Insumos: documentos do cliente; Factory opcional] --> C
  F --> D
  T[Templates] --> C
  T --> D
  C --> G[Gate técnico]
  D --> G
  G --> K{Cobri tudo. Posso criar o repositório?}
  K -- confirmação explícita --> R[Repositório do cliente]
  K -- não --> D
```
