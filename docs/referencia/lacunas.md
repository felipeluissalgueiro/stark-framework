# Lacunas e propostas

Consolidado em 08/12/2026 (horário de Brasília), conferido contra `e5bed1d` na branch `feat/template-inicial`. Cada lacuna foi verificada no código, salvo indicação. O que for corrigido deve sair desta lista no mesmo PR da correção.

## Lacunas abertas
| # | Lacuna | Onde | Proposta |
|---|---|---|---|
| L-01 | Cliente HTTP da JEV não implementado; endpoint em aberto (D-03) | `factory/jev/` | Implementar em PR próprio dentro de `factory/`, depois de D-03 |
| L-02 | Não confirmado se o limite de 32 KiB da JEV inclui as perguntas (hipótese registrada; a pasta usa a leitura conservadora) | `factory/jev/README.md` | Confirmar com a fonte da JEV |
| L-05 | CI não ativado (D-06) | `ci/` | Mover para `.github/workflows/` por quem tem permissão de workflow |
| L-06 | Opção "template" do repositório (D-04) | configuração do repositório | **Resolvida em 09/12/2026: ligada** |
| L-07 | Metadados de autor identificam pessoa no histórico; a varredura só avisa (D-05) | histórico do Git | Decisão do Felipe; alternativa registrada: squash no merge com autor noreply |
| L-08 | Catálogo de skills revisado não importado; só o modelo existe (D-07) | `templates/skills/` | Seguir `docs/RUNTIME-PENDENTE.md` |
| L-09 | Runtime, telemetria e feedback do loop não importados | `docs/RUNTIME-PENDENTE.md` | Seguir o plano do próprio arquivo |
| L-10 | App Builder: versão, modelo, importação de pasta, modo API, login e permissões, limites e custo em créditos não documentados | `docs/SYSTEM-DESIGN-G4.md` | Levantar com o time do G4 OS |
| L-11 | Varredura depende de Bash; sem equivalente para Windows sem Git Bash ou WSL | `scripts/varredura.sh` | Portar para Python da biblioteca padrão |
| L-15 | gitleaks não rodou nesta conferência local (só no CI, que não está ativo) | `ci/verificacoes.yml` | Rodar no CI quando ativado |
| L-16 | Nenhum uso real do template com cliente registrado; o playbook segue "Em validação" | operação | Registrar a primeira aplicação como evidência |
| L-17 | Nenhum ADR nem RFC registrado em `docs/adr/` e `docs/rfc/`, embora as pastas e modelos existam | `docs/adr/`, `docs/rfc/` | Registrar o primeiro ADR quando D-02 for decidida |

## Resolvidas (conferido em `d38b6ed`)
| # | Lacuna antiga | Resolução |
|---|---|---|
| L-03 | "quatro documentos" × cinco tipos de insumo | Textos padronizados como "cinco tipos de insumo (quatro documentos + formulário de processos)" em `docs/ARQUITETURA.md`, `factory/README.md` e `factory/insumos/README.md` |
| L-04 | Etapa de Mermaid do CI sem `docs/` nem `galts/` | `ci/verificacoes.yml` agora roda `validar_mermaid.py processos/ templates/ framework/ rotinas/ docs/ galts/` |
| L-12 | `conferir_rotina` e `rotinas_da_pasta` duplicadas no gate | Duplicatas removidas; cada função aparece uma vez |
| L-13 | Título de `RUNTIME-PENDENTE.md` | Agora "Pendente de importação (estado atual do template)" |
| L-14 | Sem pasta de ADR/RFC | `docs/adr/` e `docs/rfc/` criadas, com modelos |

## Resolvidas antes desta documentação (conferido em `0d2a7f3`)
- Grafia Galt / Galts aplicada em todo o repositório (D-01), com pasta `galts/`, `docs/GALTS.md`, ids `galt-<slug>` e scripts.
- 12 Galts com "Responde a" e `insumos_origem`.
- `gate_tecnico.py` aceita `apps/<id>`, valida rotinas e reprova pasta sem nada reconhecível; `cobertura.py` não conta molde nem `<preencha>`.
- `varredura.sh` aceita `--historico` antes ou depois da pasta e avisa sobre metadados de autor.
- Factory opcional e isolada; método em `framework/metodo/`; `framework/INSUMOS.md`.
- Abertura pergunta o modo primeiro em todos os documentos.
- Fatias da JEV em 28 KiB (máximo 29 KiB) para nenhuma chamada passar de 32 KiB.
- Caminho do validador corrigido em `factory/CONTRATO-SAIDA.md`.
- Exemplos antigos de rotina reescritos no padrão novo.
- Pasta de trabalho definida: `rascunho/<cliente>/`, fora do Git.
- Testes dos validadores em `scripts/testes/`.

## Novas no estado `d38b6ed` (fato)
- Gate reprova `<preencha` em todas as áreas da cobertura do cliente, ignorando moldes e exemplos; na raiz do template, reprova Galts, `empresa/` e `rotinas/pacote-generico/` (esperado).
- Cobertura exige estrutura mínima e conteúdo por área, aceita lacuna explícita como tratada e tem os modos `--molde` e `--cliente`.
- README e `docs/COMO-PREENCHER.md` passam a dizer que o preenchimento acontece em `rascunho/<cliente>/`.

## Novas no estado `e5bed1d` (fato)
Nenhum item aberto desta lista foi resolvido pelas mudanças de `e5bed1d`; as mudanças tratam regras de cobertura e gate, não as lacunas L-01, L-02, L-05 a L-11 e L-15 a L-17.
- Lacuna só conta com motivo ou fonte que falta; `<lacuna>`, `<lacuna: …>` e `(lacuna)` soltos não contam.
- Cobertura mostra `lacunas: <n> de <m> campo(s)` por área; acima de 50%, `[COBERTA COM LACUNAS]`, com aviso e sem bloquear.
- Fachadas ("a definir", "tbd", "pendente", "sim não" etc.) deixam o campo pendente.
- Molde detectado pelo marcador `.g4-molde` na raiz; no repo do cliente, README, catálogo e exemplos com `<preencha>` reprovam no gate.
- 39 testes dos validadores.

## Propostas desta documentação (não aplicadas)
- P-01: incluir `docs/` e `galts/` na etapa de Mermaid do CI (aplicada na base, `d38b6ed`).
- P-02: manter `docs/referencia/` como a referência completa e o `MANUAL.md` como índice curto, sem uma terceira documentação paralela.
- P-03: a cada PR que mudar contrato, script ou estrutura, atualizar a seção correspondente desta pasta e reprojetar o playbook no Notion por seção.
