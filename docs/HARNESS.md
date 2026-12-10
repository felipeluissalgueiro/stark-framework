# Portabilidade: o template roda em qualquer harness

**Harness** = o ambiente que executa o agente (um app de chat com agentes, uma CLI de código, um orquestrador próprio). Este template é **só conteúdo**: Markdown, JSON e scripts Python da biblioteca padrão. Não depende de um harness específico e **não traz chave embutida**.

## O que o harness injeta
| O quê | Como | Exemplo de nome (nunca o valor) |
|---|---|---|
| Contexto do cliente | Arquivos da pasta de trabalho do cliente (`rascunho/<cliente>/`: `empresa/`, `insumos/`; opcional: saída da Factory) | — |
| Credenciais | Variáveis de ambiente ou cofre do próprio harness | `JEV_API_KEY`, `LLM_API_KEY` |
| Ferramentas | Conectores do harness (leitura de documentos, criação de repositório, mensageria) | — |
| Identidade de quem confirma | Usuário autenticado no harness | — |

Modelo de declaração: [`harness/contexto.modelo.yaml`](../harness/contexto.modelo.yaml). No G4 OS, a chave própria de cada pessoa é fornecida pela plataforma; o template só referencia o **nome** da variável.

## Regras
1. Nenhum segredo, token, chave, senha ou URL com credencial no repositório, em log, em issue ou em mensagem. Só o **nome** da variável.
2. `.env`, chaves e cofres locais ficam fora do Git (`.gitignore`).
3. Script que precisa de credencial lê a variável de ambiente e, se ela não existir, **para com mensagem clara** (ou registra a lacuna), sem valor padrão embutido.
4. Capacidade que o harness não tem vira lacuna declarada, não simulação silenciosa (ex.: `jev.situacao = "indisponivel"`).
5. Os validadores (`scripts/*.py` e, se a Factory existir, `factory/scripts/*.py`) rodam com `python3` puro, sem instalar nada.

## Conferência
- `scripts/varredura.sh --historico` antes de cada push (varre a árvore e o histórico do Git).
- CI pronto em `ci/verificacoes.yml` (varredura, gitleaks, validadores e links). **Pendente de ativação:** mover para `.github/workflows/` exige um push com permissão de workflow; até lá, rodar os mesmos comandos localmente (ver `docs/MANUAL.md`).
