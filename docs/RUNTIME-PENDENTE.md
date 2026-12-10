# Pendente de importação (estado atual do template)

Este repositório traz a **camada de template** (empresa, Galts, rotinas, processos, templates das seis categorias, framework de abertura e geração, docs, harness e validadores em Python puro). Ficaram para um PR seguinte, **com limpeza e varredura**:

| Item | Observação |
|---|---|
| Runtime (`g4/`, `core/`, `adapters/`, `_core/`) | Poucos arquivos com marcadores pessoais, mas o núcleo lê um perfil do dono com **hash fixo na allowlist** (`core/src/profile_contract.rs`): trocar por hash configurável/`empresa/` antes de importar. |
| Catálogo de skills | A maioria dos arquivos tem referências pessoais ou específicas; cada skill precisa de revisão. |
| Testes e ferramentas | Dependem do runtime. |
| Implantação (VPS, tokens, rede privada) | **Não importar**: infraestrutura privada. |
| Dados de cliente encontrados no repositório de origem | Não copiar; avisar o responsável. |

## Estado atual (08/12/2026, arquitetura v5)
**Já está no template (sem depender do runtime):**
- contrato de sessão (`docs/SESSAO.md`), manual (`docs/MANUAL.md`), quality gates (`docs/QUALITY-GATES.md`), alçadas e stack e contas (`empresa/`);
- abertura em dois modos, cobertura, checkpoint do repositório do cliente e pasta de trabalho `rascunho/<cliente>/` (`framework/`);
- 12 Galts com "Responde a" e `insumos_origem`, 14 rotinas e 4 exemplos construídos no padrão novo, modelos de skill, fluxo, app e dashboard;
- método de decisão skill × Galt × app no núcleo (`framework/metodo/`); `factory/` opcional e isolada;
- validadores em Python puro (`scripts/`: Mermaid, links, gate técnico com apps e rotinas, cobertura que não conta molde, varredura com histórico e autores) e seus testes (`scripts/testes/`).

**Continua pendente** (ver também `docs/DECISOES-EM-ABERTO.md`):
- runtime, catálogo de skills revisado, cliente HTTP da JEV, telemetria e feedback do loop;
- CI ativo em `.github/workflows/` (hoje em `ci/verificacoes.yml`, exige push com permissão de workflow);
- metadados de autor no histórico (D-05).
