# Prompt: apps para o App Builder do G4 OS

Aplique [`base.md`](base.md).

- **App só quando é preciso um registro compartilhado ao longo do tempo** (painel com edição, cadastro, fila de trabalho, portal). Se for só leitura, é dashboard. Se for tarefa pontual, é skill.
- Proponha de 0 a 12 apps; quantidade guiada pela evidência, não por meta.
- **Regra obrigatória:** todo app segue o [system design do G4](../../../docs/SYSTEM-DESIGN-G4.md) e usa o design system `@g4ai/ds`; declare `design_system: "@g4ai/ds"`.
- Para cada app, gere a pasta a partir de [`templates/apps/app-builder/`](../../../templates/apps/app-builder/00-LEIA-ME-modelo.md): `00-LEIA-ME.md`, `01-briefing.md`, `02-prd.md` (com RNF-DS e RNF-SEG), `03-rfc-<tema>.md` (1 a 4 temas: modelo-de-dados, telas-e-fluxos, integracoes, permissoes) e `04-adr-stack.md`.
- Cada documento tem os títulos obrigatórios do modelo, incluindo "Fatos e fontes", "Hipóteses" e "Lacunas".
- Também: `features` (3 a 8), `usa_skills` e `usa_galts` (ids gerados antes). Mockup, se houver, com dados fictícios e a frase "Dados de exemplo".
- Projeto de melhoria (ajuste de processo sem software) é opcional, até 2, fora da pasta de apps.
