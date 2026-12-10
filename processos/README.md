# Processos do cliente

Retrato de **como o trabalho funciona hoje**, sem a solução proposta, em diagramas Mermaid. É a sétima área do Framework e a base de Galts, skills, rotinas, fluxos, apps e dashboards.

## Fontes (só estas duas, mais o que houver)
1. **Formulário de processos** que o cliente preenche (`formulario_processos`). Perguntas-modelo em [`formulario-modelo.md`](formulario-modelo.md).
2. **Onboarding**: o que foi identificado na reunião (`onboarding`).

Aprofundamento e Process AI, quando existirem, complementam. Divergência entre fontes vira lacuna, não escolha silenciosa.

## Quem faz o quê
| Etapa | Quem | Saída |
|---|---|---|
| Trazer textos e dados dos processos | Documentos do cliente (ou a Factory, se usada: `factory/`, opcional) | processos descritos, com origem e evidência |
| Gerar o retrato e o diagrama | LLM do Framework, com [`framework/gerador/prompts/processos.md`](../framework/gerador/prompts/processos.md) | `processos/<id>.md` no repo do cliente |
| Conferir o diagrama | `scripts/validar_mermaid.py` (determinístico) | aprovado ou lista de problemas |
| Gate técnico | `scripts/gate_tecnico.py` + revisão humana | segue o [system design do G4](../docs/SYSTEM-DESIGN-G4.md) |

## Arquivos
- [`_modelo.md`](_modelo.md): modelo de um processo.
- [`exemplos/proc-exemplo.md`](exemplos/proc-exemplo.md): exemplo fictício.
- No repo do cliente: um arquivo por processo, `processos/proc-<area>-NN.md`, e um `processos/README.md` com o índice por área.
