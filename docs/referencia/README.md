# Documentação completa do G4 Framework Template

Referência técnica e operacional do template, escrita pela persona Documentação (Dev) com a skill `g4-documentar-software`. Complementa o [manual curto](../MANUAL.md) e a [arquitetura](../ARQUITETURA.md); não os substitui. Quando houver diferença entre este conjunto e o arquivo de origem citado, **vale o arquivo de origem** e a diferença deve virar lacuna em [`lacunas.md`](lacunas.md).

## Escopo e estado
- **Escopo:** todo o conteúdo versionado do template: `framework/`, `templates/`, `processos/`, `empresa/`, `galts/`, `rotinas/`, `rascunho/` (só o README), `harness/`, `scripts/`, `ci/`, `docs/` e a pasta opcional `factory/`.
- **Base documentada:** branch `feat/template-inicial`, commit de referência registrado em [Referência de versão](#referência-de-versão).
- **Estado:** em validação. Revisão técnica pelo Líder Técnico (Dev) pendente; nenhum uso real com cliente registrado.
- **Grafia:** **Galt / Galts** (decisão D-01 do Felipe, 08/12/2026), já aplicada no código: pasta `galts/`, `docs/GALTS.md`, ids `galt-<slug>`.

## Como ler (convenção)
Cada documento separa:
- **Fato:** o que está no repositório, com o caminho do arquivo.
- **Lacuna:** o que falta, diverge ou não tem fonte.
- **Proposta:** sugestão ainda sem decisão. Nenhuma proposta deste conjunto foi aplicada.

## Índice
| # | Documento | Conteúdo |
|---|---|---|
| 1 | [`componentes.md`](componentes.md) | Cada pasta: responsabilidade, arquivos principais, entradas, processamento, saídas, invariantes e armadilhas |
| 2 | [`contratos.md`](contratos.md) | Contratos entre componentes: saída da Factory, harness, sessão, cobertura, checkpoint, gate técnico, Galt, rotina, alçadas |
| 3 | [`decisoes.md`](decisoes.md) | Decisões registradas, alternativas e decisões em aberto |
| 4 | [`operacao.md`](operacao.md) | Execução local, validadores com resultado conferido, fluxo de PR, falhas e recuperação, armadilhas e FAQ |
| 5 | [`lacunas.md`](lacunas.md) | Lacunas consolidadas e propostas, com o arquivo de origem |
| 6 | [`../diagramas/arquitetura.md`](../diagramas/arquitetura.md) | Diagramas Mermaid (fonte única): componentes, fluxo de negócio e decisões |

## O que é o template (fato)
Template genérico e modular para montar a operação de IA de uma empresa-cliente. Fonte: [`README.md`](../../README.md).
- Nenhum dado de cliente mora aqui. O trabalho de um cliente é feito em `rascunho/<cliente>/` (fora do Git) e, no checkpoint, vira um repositório privado próprio, sem fork e sem histórico.
- É **só conteúdo**: Markdown, JSON, YAML e scripts em Python 3 da biblioteca padrão e Bash. Não há runtime, servidor nem dependência instalável. Fonte: [`docs/HARNESS.md`](../HARNESS.md).
- Quem gera a solução do cliente é o **LLM do Framework**, rodando no harness escolhido, em cima dos templates. Os insumos vêm dos documentos do cliente; a **Factory** (`factory/`) é fonte opcional e o núcleo funciona sem ela. Fontes: [`docs/ARQUITETURA.md`](../ARQUITETURA.md), [`framework/INSUMOS.md`](../../framework/INSUMOS.md).
- O repositório do cliente só é criado com confirmação explícita, no checkpoint final. Fonte: [`framework/checkpoint-repositorio.md`](../../framework/checkpoint-repositorio.md).

## Stack real (fato)
| Item | Uso | Fonte |
|---|---|---|
| Markdown | Templates, contratos e documentação | todo o repositório |
| Mermaid (`flowchart TD` / `flowchart LR`) | Diagramas de processos, rotinas e arquitetura | `scripts/validar_mermaid.py` |
| JSON e JSON Schema | Saída da Factory opcional e perguntas da JEV | `factory/schemas/insumos.schema.json`, `factory/jev/perguntas.json` |
| YAML | Declaração do harness e CI | `harness/contexto.modelo.yaml`, `ci/verificacoes.yml` |
| Python 3, só biblioteca padrão (`unittest` nos testes) | Validadores determinísticos e seus testes | `scripts/*.py`, `scripts/testes/test_validadores.py`, `factory/scripts/validar_insumos.py` |
| Bash, `grep`, `awk`, `git` | Varredura de segredos e dados pessoais | `scripts/varredura.sh` |
| GitHub Actions (pendente de ativação, D-06) | CI com varredura, gitleaks, links, Mermaid, testes e gate | `ci/verificacoes.yml` |
| Pacote `@g4ai/ds` e App Builder do G4 OS | Alvo dos apps e dashboards gerados (não é dependência do template) | `docs/SYSTEM-DESIGN-G4.md` |

## Referência de versão
| Item | Valor |
|---|---|
| Repositório | `Gestao-Quatro-Ponto-Zero/g4-framework-template` (privado) |
| Branch documentada | `feat/template-inicial` (PR #1 para `main`, aberto) |
| Commit de referência | ver a descrição do PR desta documentação (o commit-base muda a cada rebase) |
| Arquitetura | versão 5 (PR #2, mesclado em `feat/template-inicial` em 08/12/2026) |
| Origem | framework pessoal de origem e G4 Factory, por cópia limpa sem histórico. Fonte: [`ORIGEM.md`](../../ORIGEM.md) |

Histórico resumido da branch (08/12/2026, horário de Brasília):
| Commit | Assunto |
|---|---|
| `acb392c` | Commit inicial: README curto e `.gitignore` |
| `a4e9da8` | Template inicial: empresa, personas, pacote de rotinas e template de construção |
| `bf32bc6`, `d8822e5` | Frente 1: seis categorias de template; personas com limites, papel no cliente e alçadas |
| `be8ca52` | Frente 2: `factory/` encapsulada como camada de pesquisa |
| `ad15839` | Frente 3: processos do cliente em Mermaid com validador |
| `2512d13` | Frente 4: abertura com dois modos e prompts do gerador |
| `e22e4fa` | Frente 5: checkpoint de criação do repositório, cobertura e contrato de sessão |
| `bbe320d` | Frente 6: template portátil (harness, stack e contas, varredura com histórico, CI) |
| `2c8a62f` | Frente 7: gate técnico do system design G4 |
| `0505c13`, `ee484d9`, `0c9512d` | Docs da arquitetura v5, ORIGEM e CI em `ci/` |
| `402c4c9` | Merge do PR #2 (arquitetura v5) |
| `dbf272b`, `0b14460` | Rotinas: 14 modelos no padrão novo, catálogo e exemplos |
| `f5cd8aa` | Registro de decisões em aberto |
| `1b3b9e5` | Validadores: gate aceita `apps/<id>` e valida rotinas; cobertura não conta molde nem `<preencha>`; varredura aceita a flag em qualquer posição e avisa sobre autores; testes |
| `d9d4b6b` | Rotinas: exemplos antigos reescritos; `secretaria-mensageria` renomeada |
| `9f57f29` | Galts: "Responde a" e `insumos_origem` nos 12 modelos; pasta de personas renomeada para `galts/` (D-01) |
| `8bfffaa` | Factory opcional e isolada; método em `framework/metodo/`; `framework/INSUMOS.md`; abertura pergunta o modo primeiro; fatias da JEV em 32 KiB |
| `0d2a7f3` | Grafia Galt/Galts em todo o repositório; pasta `rascunho/<cliente>`; decisões D-01 a D-07; runtime pendente atualizado |
| `d38b6ed` | Duplicações do gate removidas; gate reprova `<preencha` em todas as áreas do cliente; cobertura exige estrutura mínima e aceita lacuna explícita; modos `--molde`/`--cliente`; CI com `docs/` e `galts/`; `docs/adr/` e `docs/rfc/`; cinco tipos de insumo |
| `e5bed1d` | Lacuna só com motivo; contagem de lacunas por área e "COBERTA COM LACUNAS" acima de 50%; fachadas; marcador `.g4-molde` no lugar de `templates/`; gate só ignora README, catálogo e exemplos no molde; testes negativos |

Esta documentação foi conferida contra `e5bed1d`.
