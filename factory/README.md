# Factory: camada de pesquisa (protótipo encapsulado)

**Status: protótipo.** Esta pasta é **opcional** e autocontida. Nada fora de `factory/` depende dela (o núcleo funciona se ela for removida) e ela não define contrato transversal no núcleo do Framework. O método de decisão skill × Galt × app mora no núcleo, em [`framework/metodo/`](../framework/metodo/METODO-SKILL-GALT-APP.md); a Factory apenas o usa. A única interface com o resto do template é o arquivo de saída descrito em [`CONTRATO-SAIDA.md`](CONTRATO-SAIDA.md).

## O que a Factory faz
- Lê os **seis tipos de insumo** do cliente: os quatro documentos (call de venda, onboarding, aprofundamento e Process AI), o formulário de processos e a entrevista guiada (`entrevista`, D-09), ou o que houver deles (ver `factory/CONTRATO-SAIDA.md` e [`framework/INSUMOS.md`](../framework/INSUMOS.md)).
- Extrai as **dores do cliente** e os **processos descritos**, cada item com `insumos_origem` e `evidencia`.
- Usa o **motor de busca grounded na JEV** para responder perguntas de decisão tipadas (Q1–Q8) sobre os insumos, sob travas determinísticas.
- Entrega **insumos com evidência** em `factory/saida/<cliente>/insumos.json`, validados por `factory/scripts/validar_insumos.py`.

## O que a Factory NÃO faz
- **Não gera** Galts, skills, rotinas, fluxos, apps, dashboards nem diagramas. Quem gera é o **LLM do Framework** (ver [`framework/`](../framework/README.md)).
- Não guarda chave. A chave da JEV, quando usada, vem do harness por variável de ambiente (ver [`docs/HARNESS.md`](../docs/HARNESS.md)).
- Não decide sozinha: a JEV sugere; a trava determinística e a pessoa decidem.

## Fluxo
```mermaid
flowchart LR
  A[5 tipos de insumo ou o que houver] --> B[Inventário dos insumos\npresente, ausente, sem acesso]
  B --> C[Extração de dores e processos\nprompts/extrair-dores.md]
  B --> D[JEV: perguntas Q1 a Q8\njev/perguntas.json]
  D --> E{Travas determinísticas\njev/travas.md}
  C --> F[insumos.json]
  E --> F
  F --> G[validar_insumos.py]
  G --> H[LLM do Framework gera em cima dos templates]
```

## Sem JEV
Se o harness não tiver a JEV, a Factory roda só a extração por prompt (`prompts/extrair-dores.md`) e registra `jev.situacao = "indisponivel"` na saída. Isso é lacuna declarada, não falha silenciosa.

## Pastas
| Caminho | Conteúdo |
|---|---|
| `insumos/` | Como organizar os seis tipos de insumo e registrar ausências |
| `jev/` | Contrato da JEV, perguntas Q1–Q8 e travas |
| `prompts/` | Prompt de extração de dores e processos (anti-AI-slop) |
| `schemas/` | JSON Schema da saída (`insumos.schema.json`) |
| `scripts/` | Validador determinístico da saída (Python 3, só biblioteca padrão) |
| `exemplos/` | Exemplo fictício de saída (`<cliente>`) |

## Promoção ao núcleo
**Proposta, não decisão:** promover a JEV ao núcleo do Framework só por ADR, se este protótipo validar. Até lá, nada fora de `factory/` pode importar ou depender desta pasta.
