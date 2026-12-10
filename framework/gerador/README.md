# Gerador (LLM do Framework)

Prompts que o LLM do Framework usa para gerar cada área **em cima dos templates**, a partir dos insumos do cliente com evidência (documentos do cliente; a Factory é fonte opcional, ver [`../INSUMOS.md`](../INSUMOS.md)). Todos começam pela [base anti-AI-slop](prompts/base.md).

| Ordem | Área | Prompt | Template | Validador |
|---|---|---|---|---|
| 1 | Empresa | `prompts/base.md` (preencher `empresa/` só com o que os insumos sustentam) | `empresa/` | revisão humana |
| 2 | Processos | [`prompts/processos.md`](prompts/processos.md) | `processos/_modelo.md` | `scripts/validar_mermaid.py` |
| 3 | Galts | [`prompts/galts.md`](prompts/galts.md) | `galts/_modelo.md` | `scripts/gate_tecnico.py` |
| 4 | Skills | [`prompts/skills.md`](prompts/skills.md) | `templates/skills/_modelo/SKILL.md` | `scripts/gate_tecnico.py` |
| 5–6 | Rotinas e fluxos | [`prompts/rotinas-fluxos.md`](prompts/rotinas-fluxos.md) | `rotinas/construcao/TEMPLATE-ROTINA.md`, `templates/fluxos/_modelo.md` | `scripts/gate_tecnico.py` |
| 7 | Apps | [`prompts/apps.md`](prompts/apps.md) | `templates/apps/app-builder/` | `scripts/gate_tecnico.py` |
| 8 | Dashboards | [`prompts/dashboards.md`](prompts/dashboards.md) | `templates/dashboards/_modelo.md` | `scripts/gate_tecnico.py` |

Se um item não cabe em nenhum template: [`templates/_novo-template.md`](../../templates/_novo-template.md). Não force o encaixe.

Origem: prompts do mapa de automação da G4 Factory (subetapas departamentos → Galts → skills → aplicações, especificação rica e retrato de processo), adaptados para gerar arquivos Markdown nos templates, sem dependência de infraestrutura.
