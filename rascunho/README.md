# Pasta de trabalho do cliente

Aqui o agente preenche **um cliente por subpasta** (`rascunho/<cliente>/`) **antes** de o repositório do cliente existir. Tudo o que estiver em `rascunho/<cliente>/` fica **fora do Git** (só este `README.md` é versionado).

- O estado do roteiro guiado fica em `rascunho/<cliente>/onboarding/estado.json` (criado por `python3 scripts/proximo_passo.py --iniciar <cliente>`).
- Estrutura, regras e o que acontece no checkpoint: [`framework/checkpoint-repositorio.md`](../framework/checkpoint-repositorio.md).
- Cobertura: `python3 scripts/cobertura.py rascunho/<cliente>`. Gate técnico: `python3 scripts/gate_tecnico.py rascunho/<cliente>`.
- Nunca commitar dado de cliente no template. Segredos nunca entram aqui: só o **nome** das variáveis.
