# Quality gates (contrato genérico)

Adaptado do contrato de quality gates do G4 Framework (17 famílias). Todas as famílias são **classificadas** em cada entrega: aplicável, N/A justificado ou bloqueado por informação ausente. Nenhuma some por esquecimento. Gate obrigatório sem ferramenta ou evidência fica **BLOCKED**, nunca PASS.

## Ordem
Brief → PRD → RFC quando aplicável → ADRs aceitas → plano → implementação → gates pré-merge → revisão → merge autorizado → release → pós-deploy → conclusão.

Antes de executar: confirmar repo, base, HEAD, `work_id`, escopo e destino. Mudança de código, documento vinculante ou configuração invalida as evidências afetadas.

## Matriz
| # | Família | Quando se aplica e o que passa |
|---|---|---|
| 1 | cascade | Sempre: problema, plano e cadeia documental proporcionais; identidade e escopo rastreáveis |
| 2 | acceptance | Sempre: cada critério com método verificável e evidência; positivos e negativos |
| 3 | build | Código ou configuração com build: comando real do repo, saída conferida |
| 4 | test | Mudança de comportamento: testes por risco; registrar falhas e pulados |
| 5 | lint | Sempre classificar: lint, complexidade e duplicação conforme política declarada |
| 6 | review | Sempre: método de revisão explícito; achados confirmados resolvidos; dispensa não é PASS |
| 7 | integration | API, banco, integração: contrato real entre componentes, falha parcial, idempotência |
| 8 | ui.storybook | Componentes visuais com Storybook: estados normal, vazio, carregando, erro |
| 9 | ui.playwright | Jornada web: automação real de browser com asserções |
| 10 | ui.canvas | Editor interativo: renderização, edição, persistência, desfazer |
| 11 | ui.cross_stack | UI que consome backend: percorrer como usuário real, sem mocks entre camadas |
| 12 | runtime | Serviço afetado: entrada real, persistência, recuperação e erros |
| 13 | deployment_target | Deploy ou migração: conta, ambiente isolado, runbook, healthcheck |
| 14 | documentation | Sempre avaliar: docs de comportamento e operação, decisões registradas |
| 15 | observability | Serviço ou job afetado: monitores, alertas, logs e dono |
| 16 | release | Após merge autorizado: PR, artefato, configuração, janela e rollback |
| 17 | post_deploy | Após release: healthcheck, smoke, logs, versão implantada |

Transversais (classificar dentro das famílias acima): segurança, integridade de dados, isolamento, performance, arquitetura, ausência de segredos no diff.

## Para este template (documentos e validadores)
Aplicáveis por padrão: cascade, acceptance, lint (links e Mermaid), review, documentation e a varredura de segredos. As demais ficam N/A justificado enquanto o template não tiver runtime (ver [`RUNTIME-PENDENTE.md`](RUNTIME-PENDENTE.md)).
