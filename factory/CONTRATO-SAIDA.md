# Contrato de saída da Factory

Única interface entre a Factory e o LLM do Framework. Versão `factory.insumos.v1`. Schema: [`schemas/insumos.schema.json`](schemas/insumos.schema.json).

## Arquivo
`factory/saida/<cliente>/insumos.json` (pasta ignorada pelo Git; nunca versionar dado de cliente neste template). Para o núcleo usar, o agente copia o arquivo para `rascunho/<cliente>/factory-saida/insumos.json` e, no repositório do cliente, para `factory/saida/<cliente>/` só se o cliente quiser guardar a evidência.

## Campos
| Campo | Regra |
|---|---|
| `versao` | `"factory.insumos.v1"` |
| `cliente` | Identificador do cliente (no template, sempre `<cliente>`) |
| `insumos[]` | Um por documento: `tipo` (`venda`, `onboarding`, `aprofundamento`, `process_ai`, `formulario_processos`, `entrevista`), `situacao` (`presente`, `ausente`, `sem_acesso`), `fonte` (descrição, sem link privado com credencial) e `data` |
| `empresa.sistemas_cliente[]` | Sistemas que o cliente **já usa** e que os insumos citam pelo nome. Lista vazia se não houver |
| `dores[]` | `id`, `descricao`, `area`, `insumos_origem[]` (≥ 1, só tipos presentes), `evidencia` (resumo com palavras próprias), `hipotese` (bool), `impacto` (texto ou omitido) |
| `processos[]` | `id`, `nome`, `area`, `descricao`, `etapas[]` (só as descritas), `gatilho`, `fim`, `dores[]` (ids), `sistemas[]` (só de `sistemas_cliente`), `insumos_origem[]`, `evidencia`, `cobertura` (`completa no recorte`, `parcial`, `a validar`), `lacunas[]` |
| `jev` | `situacao` (`usada`, `indisponivel`, `nao_aplicavel`), `respostas[]` com `id` (Q1–Q8), `valor`, `confianca` (0–1), `trava_aplicada` (texto ou null), `cobertura` (0–1 do texto lido) |
| `lacunas[]` | O que os insumos não explicam e precisa ser confirmado com o cliente |

## Invariantes (checadas por `factory/scripts/validar_insumos.py`)
1. Todo item em `dores` e `processos` tem `insumos_origem` não vazio, só com tipos que estão `presente`.
2. Todo item tem `evidencia` não vazia.
3. `processos[].sistemas` ⊂ `empresa.sistemas_cliente`.
4. `processos[].dores` só referencia ids existentes em `dores`.
5. Ids em minúsculas, números e hífen (`^[a-z0-9][a-z0-9-]{0,59}$`), sem repetição.
6. Insumo `ausente` ou `sem_acesso` gera ao menos uma entrada em `lacunas`.
7. Resposta da JEV com confiança abaixo de 0,6 não pode ter trava nula: fica marcada para decisão humana.
