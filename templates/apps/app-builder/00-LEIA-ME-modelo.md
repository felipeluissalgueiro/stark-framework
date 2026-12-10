# App: <título> — pasta para o App Builder do G4 OS

> Modelo em branco. O LLM do Framework preenche a partir dos insumos do cliente (documentos, ou a saída da Factory quando houver) e do mapa do cliente. Origem do formato: pasta do App Builder da G4 Factory (ADR-0017), adaptada.

## Ordem de leitura (colar nesta ordem no App Builder)
1. `00-LEIA-ME.md`: este arquivo.
2. `01-briefing.md`: contexto, problema e solução proposta.
3. `02-prd.md`: objetivo, usuários, jornadas, requisitos, critérios de aceite e fora de escopo, com o RNF obrigatório do design system G4.
4. `03-rfc-<tema>.md`: de 1 a 4 RFCs, uma por tema: `modelo-de-dados`, `telas-e-fluxos`, `integracoes`, `permissoes`.
5. `04-adr-stack.md`: decisões de stack deste app dentro da stack do App Builder.

## Ligações
- **Processos que apoia:** <preencha: ids em `processos/`>
- **Galts que trabalham com o app (`usa_galts`):** <preencha>
- **Skills que o app aciona ou mostra (`usa_skills`):** <preencha>
- **Por que é app e não skill/Galt:** <preencha: qual registro compartilhado ao longo do tempo justifica a tela>

## Gate técnico
Antes de entregar, rode `python3 scripts/gate_tecnico.py apps/<id>`. Gate técnico não é aprovação de publicação.
