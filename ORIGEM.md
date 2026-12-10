# Origem

- **Fonte:** repositório privado `felipeluissalgueiro/g4-framework` (framework pessoal de origem), branch `main`, commit `9ee45c2f4993ca8eb191d7a13bb5c04a36c02fe2` (07/12/2026).
- **Método:** cópia limpa, **sem histórico** e **sem fork** do GitHub (o histórico original contém dados pessoais, de outro contexto e de infraestrutura privada).
- **O que foi reescrito a partir do original:** a ideia de perfil do dono (`docs/professional-profile.md`) virou `empresa/`; as personas viraram os Galts de `galts/`; as rotinas operacionais de bots viraram `rotinas/pacote-generico/`.
- **O que NÃO foi copiado:** infraestrutura (VPS, rede privada, tokens), relatórios, skills específicas, dados de clientes, identificadores de contas/grupos, qualquer coisa de contexto pessoal.
- **Ainda pendente de importação (com limpeza):** runtime (`g4/`, `core/`, `adapters/`) e catálogo de skills. Ver `docs/RUNTIME-PENDENTE.md`.
- **Instâncias:** cada cliente deve registrar no próprio `ORIGEM.md` o commit deste template usado.
- **Arquitetura v5 (08/12/2026):** `factory/`, `framework/gerador/`, `templates/apps/app-builder/` e `docs/SYSTEM-DESIGN-G4.md` adaptam, **sem copiar código nem histórico**, os prompts do mapa de automação (regras anti-AI-slop), os schemas de validação, o playbook de método v1.1, a convenção 1 líder + 1 por departamento e o modelo da pasta do App Builder do repositório privado da G4 Factory (commit `cd7612e3`). Nomes de clientes reais foram trocados por `<cliente>`; infraestrutura, front, chaves e a cópia do Ateliê ficaram de fora.
