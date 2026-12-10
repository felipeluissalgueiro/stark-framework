# Operação

Como rodar, conferir e recuperar. Os comandos abaixo foram executados em 08/12/2026 (horário de Brasília) num clone Linux com Python 3.13 e Bash, sobre `e5bed1d` mais esta documentação. O resultado registrado é o observado nessa execução.

## Pré-requisitos
- `git`, `bash`, `grep`, `awk` e `python3` (biblioteca padrão; nada a instalar).
- Clone com histórico completo (para `varredura.sh --historico`).
- No Windows, rodar os scripts Python com `python` ou `py -3`; `varredura.sh` precisa de Bash (Git Bash ou WSL). **Lacuna:** não há equivalente da varredura sem Bash.

## Validadores do template (conferência local)
Executar da raiz do repositório:

| Comando | Resultado observado |
|---|---|
| `bash scripts/varredura.sh --historico .` | linha final `sem segredos; 5 avisos de autor`, código 0 (e-mails mascarados; o aviso não bloqueia, D-05). Com avisos de autor a linha final é `sem segredos; N avisos de autor`; sem achados e sem avisos, `sem achados` |
| `python3 scripts/checar_links.py .` | `OK: links relativos resolvem`, código 0 |
| `python3 scripts/validar_mermaid.py processos/ templates/ framework/ rotinas/ docs/ galts/` | OK, código 0 |
| `python3 scripts/testes/test_validadores.py` | 39 testes, OK, código 0 |
| `python3 factory/scripts/validar_insumos.py factory/exemplos/insumos-exemplo.json` | `OK: 1 dores, 1 processos, jev=indisponivel`, código 0 |
| `python3 scripts/gate_tecnico.py --modelos` | `GATE TÉCNICO: OK (não é aprovação de publicação)`, código 0 |

São os passos de `ci/verificacoes.yml`, exceto o gitleaks (depende de download do binário). A etapa de Mermaid do CI já inclui `docs/` e `galts/`.

## Validadores na pasta de trabalho do cliente
| Comando | Quando |
|---|---|
| `python3 factory/scripts/validar_insumos.py rascunho/<cliente>/factory-saida/insumos.json` | Só se a Factory for usada, antes de gerar |
| `python3 scripts/validar_mermaid.py rascunho/<cliente>/processos/` | Depois de gerar os processos |
| `python3 scripts/cobertura.py rascunho/<cliente>` | Antes do checkpoint do repositório |
| `python3 scripts/cobertura.py --molde ../g4-framework-template .` ou `--cliente .` | No repositório do cliente já criado (ver [`contratos.md`](contratos.md#5-cobertura)) |
| `python3 scripts/gate_tecnico.py rascunho/<cliente>` | Antes do checkpoint do repositório |
| `python3 scripts/gate_tecnico.py rascunho/<cliente>/apps/<id>` | Conferir um app só |

## Passo a passo de uso (resumo operacional)
1. Abrir a sessão pelo [`AGENTS.md`](../../AGENTS.md) e pelo contrato de [`SESSAO.md`](../SESSAO.md); definir ou retomar o `work_id`.
2. Seguir [`framework/ABERTURA.md`](../../framework/ABERTURA.md): criar `rascunho/<cliente>/`, perguntar o modo e registrar a escolha.
3. Levantar os insumos em `rascunho/<cliente>/insumos/`; oferecer a Factory se a pasta existir (opcional) e validar a saída dela.
4. Gerar área por área na ordem da cobertura, com os prompts de `framework/gerador/prompts/` e o método de `framework/metodo/`.
5. Rodar `cobertura.py` e `gate_tecnico.py` em `rascunho/<cliente>`.
6. Apresentar o checkpoint e só criar o repositório com confirmação explícita; levar `rascunho/<cliente>/` para ele e registrar o commit do template no `ORIGEM.md` da instância.
7. Rodar `varredura.sh --historico` e abrir PR. Merge, publicação, envio e acesso seguem `empresa/alcadas.md`.

## Fluxo de contribuição no template
1. Branch a partir da branch de trabalho vigente (hoje `feat/template-inicial`); nunca commit direto na `main`.
2. Rodar os validadores da tabela acima.
3. Abrir PR com o checklist de [`.github/PULL_REQUEST_TEMPLATE.md`](../../.github/PULL_REQUEST_TEMPLATE.md).
4. Revisão técnica. Merge só com ordem humana explícita.

## Falhas e recuperação
| Sintoma | Causa provável | Recuperação |
|---|---|---|
| `varredura.sh` lista arquivo e tipo | Padrão de segredo ou dado pessoal na árvore ou no histórico | Remover da árvore; se estiver no histórico, tratar como incidente (rotacionar a credencial e reescrever o histórico só com autorização) |
| `varredura.sh` mostra AVISO de autor | Metadado de autor identifica pessoa | Não bloqueia; decisão D-05 antes de publicar o repositório |
| `checar_links.py` reprovado | Arquivo movido ou renomeado | Corrigir o link ou o caminho; placeholders com `<` são ignorados |
| Teste `NucleoSemFactory` reprovado | Link Markdown do núcleo para `factory/` | Trocar o link por texto (caminho em código) |
| `validar_mermaid.py` reprovado | Bloco sem `flowchart TD/LR`, com `click`, link, HTML ou diretiva | Reescrever o bloco; evitar `<...>` dentro do Mermaid |
| `validar_insumos.py` reprovado | Item sem evidência ou origem, id inválido, sistema fora de `sistemas_cliente` | Corrigir a extração; não gerar sobre insumo reprovado |
| `cobertura.py` com `[FALTA]` ou pendente | Área sem item válido, cópia de molde, `<preencha`, fachada ("a definir", "tbd", "pendente" etc.), lacuna solta sem motivo ou `NA.md` incompleto | Preencher, marcar `<lacuna: motivo>` com o motivo ou a fonte que falta, apagar o que não se aplica ou justificar em `NA.md` com motivo, evidência e quem decidiu |
| `cobertura.py` com `[COBERTA COM LACUNAS]` | Mais de 50% dos campos da área são lacuna válida | Não bloqueia; o resumo avisa e não mostra "Todas as áreas cobertas". Seguir ao checkpoint só com confirmação explícita e apresentar as lacunas |
| Validadores tratam o repo do cliente como molde | O repo do cliente ainda tem `.g4-molde` | Remover `.g4-molde` do repo do cliente |
| `gate_tecnico.py` REPROVADO | Seção obrigatória ausente, `<preencha>` remanescente, credencial suspeita ou pasta sem nada reconhecível | Completar o item; marcar lacuna explícita onde faltar fonte |
| JEV indisponível | `JEV_API_KEY` ausente ou cliente HTTP não implementado | Seguir só com os documentos ou com a extração por prompt e registrar `jev.situacao = "indisponivel"` |
| Timeout ao escrever ou enviar | Resultado desconhecido | Reler o destino antes de repetir ([`SESSAO.md`](../SESSAO.md)) |

## Armadilhas conhecidas (fato, verificadas em 08/12/2026)
1. **`cobertura.py .` e `gate_tecnico.py .` na raiz do template reprovam** (só há molde). É o esperado: para o template, usar `gate_tecnico.py --modelos`; para o cliente, `rascunho/<cliente>`.
2. **O CI não roda sozinho** enquanto `ci/verificacoes.yml` não for movido para `.github/workflows/` (D-06).
3. **Mermaid não aceita `<...>`**: o validador trata como HTML.
4. **Link do núcleo para `factory/` reprova os testes**, mesmo com a pasta presente.
5. **`rascunho/<cliente>/` não vai para o Git**: o que não for levado ao repositório do cliente no checkpoint fica só na máquina local.

## FAQ (perguntas reais surgidas na revisão)
- **A Factory gera os Galts?** Não. A Factory só entrega insumos com evidência; quem gera é o LLM do Framework.
- **Posso criar o repositório do cliente antes de cobrir todas as áreas?** Não. Só no checkpoint final, com confirmação explícita.
- **Gate técnico aprovado autoriza publicar?** Não. Gate técnico não é aprovação de publicação, merge ou deploy.
- **Existe pasta separada para os Galts?** Não. Os Galts são as personas adaptadas ao cliente, em `galts/`.
- **Preciso da Factory?** Não. Ela é opcional; o núcleo funciona só com os documentos do cliente.
- **Onde gero antes de o repositório do cliente existir?** Em `rascunho/<cliente>/`, fora do Git.
- **Onde ficam as chaves?** No harness, por variável de ambiente ou cofre. No repositório só o nome da variável.
- **E se não houver JEV?** Segue com os documentos; se a Factory for usada, ela roda só a extração por prompt e registra `jev.situacao = "indisponivel"`.
