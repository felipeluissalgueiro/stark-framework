---
name: g4-framework-instanciar-cliente
description: >-
  Use quando for criar o repositório de um cliente G4 a partir do G4 Framework
  Template (empresa, processos, Galts, skills, rotinas, fluxos, apps e
  dashboards), adaptando ao cliente e conduzindo o onboarding guiado.
---
# G4 Framework: instanciar um cliente a partir do template

Resultado: repositório privado do cliente, criado a partir do template, com as 8 áreas preenchidas a partir dos insumos reais, lacunas e decisões pendentes registradas, validadores rodados e PR aberto **sem merge**.

- Template: https://github.com/Gestao-Quatro-Ponto-Zero/g4-framework-template (privado, "Template repository" ligado desde 09/12/2026)
- Playbook (passo a passo completo): https://app.notion.com/p/431b431349e18175bb9cf6dacac5db45
- Pré-requisitos: acesso de leitura ao template, `git`, `gh` (GitHub CLI) autenticado e `python3`.

## Onde esta skill mora
`.agents/skills/g4-framework-instanciar-cliente/SKILL.md`, no template. **Não** fica em `skills/`: essa pasta é a área de skills **do cliente**, e os validadores (`cobertura.py`, `gate_tecnico.py`) conferem tudo que está nela pelo molde de skill do cliente (`templates/skills/_modelo/SKILL.md`).

## Limites (valem em todos os passos)
- Grafia: **Galt** (singular) e **Galts** (plural).
- Segredos nunca no chat, no repositório ou em log; só o **nome** da variável.
- Dado do cliente fica só no repositório do cliente (ou em `rascunho/<cliente>/` do template, ignorada pelo Git). Nunca no template.
- Mensagem ao cliente ou a terceiros só como rascunho. Convite, permissão e compartilhamento quem faz é a pessoa responsável.
- Gate técnico não é aprovação de merge, publicação nem deploy.
- Separar fato, relato, hipótese, proposta e decisão. O que não tem fonte vira lacuna, nunca invenção.
- Uma pergunta por turno, em múltipla escolha. Quem decide é a pessoa, nunca o agente.

## Entradas
`<cliente>` (identificador curto, sem dado pessoal), organização do GitHub onde o repo vai ficar, documentos do cliente (venda, onboarding, aprofundamento, Process AI, formulário de processos). Sem documento, a fonte é a entrevista guiada.

## Passos
1. **Abrir o template.** Clonar `Gestao-Quatro-Ponto-Zero/g4-framework-template` e ler `AGENTS.md`, `README.md` e `onboarding/ROTEIRO.md`. Anotar o commit do template usado (`git rev-parse HEAD`; vai para `ORIGEM.md`).
2. **Iniciar o estado (passo 0 do roteiro):** `python3 scripts/proximo_passo.py --iniciar <cliente> --por "<quem>"`. Isso cria `rascunho/<cliente>/onboarding/estado.json` e já registra o passo 0. A cada passo, rodar `python3 scripts/proximo_passo.py rascunho/<cliente>` para ver o passo atual e a pergunta, e `python3 scripts/proximo_passo.py rascunho/<cliente> --concluir N --por "<quem>" --decisao "<texto>"` para registrar. Passe a pasta `rascunho/<cliente>` sempre que houver mais de um rascunho. O script não deixa pular passo.
3. **Modo (passo 1 do roteiro).** O script já mostra a pergunta. Registrar com `--concluir 1 --modo <guiado|completo> --por "<quem>" --decisao "<texto>"`: `completo` gera tudo e mostra no checkpoint; `guiado` (lockstep) faz uma área por vez, com decisão a cada área.
4. **Insumos (passo 2).** Colocar as fontes em `rascunho/<cliente>/insumos/` e fazer o inventário em `rascunho/<cliente>/insumos/README.md` (código, tipo, situação, fonte e data). Tipos válidos: `venda`, `onboarding`, `aprofundamento`, `process_ai`, `formulario_processos`, `entrevista`. Se não houver documento, conduzir a **entrevista guiada** com `onboarding/entrevista.modelo.md`: copiar para `insumos/entrevista-<AAAA-MM-DD>.md`, uma pergunta por turno, registrar quem respondeu e a data com fuso, marcar cada resposta como relato, fato (só com documento ou sistema conferido) ou hipótese, e incluir a linha `entrevista` no inventário. Fonte inacessível vira lacuna com motivo; nunca contornar acesso.
5. **Gerar na ordem do roteiro (passos 3 a 10)**, em `rascunho/<cliente>/`, usando os moldes de `templates/` e os prompts de `framework/gerador/`: `empresa/` → `processos/` (Mermaid, com Objetivo e Gatilho) → `galts/` → `skills/` → `rotinas/` → `fluxos/` → `apps/` → `dashboards/`. Os Galts vêm depois de processos porque cada Galt precisa de caso recorrente, departamento e a quem responde. No modo guiado, cada área segue "artefato → crítica → uma decisão → registro → segue / repensa / mata". No modo completo, registrar as áreas com `--situacao gerado`.
6. **Rastreabilidade.** Todo item tem `insumos_origem` (só de fontes que existem) e evidência resumida com palavras próprias. Nenhum número, nome ou sistema fora dos insumos. Hipótese marcada como hipótese.
7. **Apps só como proposta:** `apps/<id>/` com `01-briefing`, `02-prd`, `03-rfc` e `04-adr-stack`, marcados "proposta, ainda não validada"; ou `apps/NA.md` com motivo, evidência e quem decidiu.
8. **Lacunas:** `<lacuna: motivo ou fonte que falta>` ou "Preencher após <evento>". Consolidar em `lacunas.md` (lacuna, quem resolve, impacto). Área que não se aplica vai em `NA.md` (motivo, evidência, quem decidiu). Se uma área passar de 50% de lacunas, avisar a pessoa.
9. **Validação e revisão (passo 11 do roteiro).** Rodar os validadores na pasta de trabalho e guardar a saída em `rascunho/<cliente>/validadores/`:
   - `python3 scripts/cobertura.py rascunho/<cliente>`
   - `python3 scripts/gate_tecnico.py rascunho/<cliente>`
   - `python3 scripts/validar_mermaid.py rascunho/<cliente>/processos/` (e demais pastas com diagrama)
   - `python3 scripts/checar_links.py rascunho/<cliente>`
   Listar hipóteses e itens "a validar" e perguntar qual validar primeiro, ou se a pessoa aceita as hipóteses e lacunas como estão.
10. **Checkpoint antes de criar o repo (passo 12 do roteiro):** apresentar o resumo por área (contagens, hipóteses, lacunas) e perguntar "Posso criar o repositório do cliente?" com 1) sim, criar agora; 2) não, quero revisar uma área. Só vale confirmação explícita. Registrar quem confirmou e quando.
11. **Criar o repositório privado do cliente**, por um dos dois caminhos:
    - **"Use this template"** no GitHub (gera um repositório novo sem o histórico do template); ou
    - cópia limpa do commit do template, com `gh repo create <org>/g4-framework-<cliente> --private`.
    Levar o conteúdo de `rascunho/<cliente>/` para a raiz do repo novo. Do template, o repo do cliente recebe `scripts/` (sem `scripts/testes/`), `onboarding/` (ROTEIRO, README, modelos) com o `estado.json` do cliente, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` e `.github/copilot-instructions.md`, e o bloco "Agente: comece aqui" no README. **Remover `.g4-molde`** (o marcador faz os validadores tratarem o repo como molde). Escrever `ORIGEM.md`: commit do template, modo, checkpoint (quem e quando), o que veio do template. Repo privado, sem histórico de outro cliente. Criar o repo não autoriza convite, merge, envio nem deploy.
12. **Validadores no repo do cliente**, guardando a saída em `validadores/`:
    - `python3 scripts/cobertura.py --cliente .`
    - `python3 scripts/gate_tecnico.py .`
    - `bash scripts/varredura.sh --historico .`
    - `python3 scripts/checar_links.py .`
    - `python3 scripts/validar_mermaid.py processos/ rotinas/ galts/ docs/`
    - `python3 scripts/proximo_passo.py` (deve apontar o passo 11, revisão das hipóteses com o cliente)
13. **PR sem merge:** branch `feat/instancia-<cliente>`, commit só do escopo e checklist (sem segredo, sem dado de outro cliente, gate não é aprovação). O merge é da pessoa responsável.
14. **Passos 11 e 12 com o cliente:** revisar hipóteses e lacunas com ele, registrar as decisões com `--concluir` e fechar.

## Instalação no cliente
- **Cliente técnico:** dar acesso ao repo e pedir para ele clonar e abrir no agente dele (Claude, Codex, Cursor, Gemini, Copilot ou Grok). O agente lê o `AGENTS.md` e retoma do passo atual.
- **Cliente não técnico:** fazer junto, ao vivo na reunião, ou deixar tudo instalado antes para ele chegar usando.

## Verificação
- Cobertura sem "FALTA", gate com código 0 e resumo por área com "lacunas: n de m".
- Varredura sem segredo.
- Nenhum dado do cliente fora do repo dele; `.g4-molde` ausente no repo do cliente.
