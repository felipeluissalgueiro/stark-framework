# RFC-0001: onboarding guiado ao abrir o repositório

- **Situação:** em revisão (D-08, D-09 e D-10 decididas pelo Felipe em 09/12/2026, 05h42 BRT; o PR segue sem merge)
- **Data:** 2026-12-08
- **Autor:** Líder Técnico (Dev)
- **Revisores:** Felipe (decide), time técnico

## Problema
Quem abre o template ou um repositório de cliente num agente encontra um README que descreve a estrutura, mas não diz ao agente **o que fazer primeiro**. O agente lê, resume e espera. A empresa que quer usar o framework sozinha não tem quem a conduza. Fonte: pedido do Felipe em 08/12/2026 (relato), comparando com o Hive, cujo `/hive-setup` conduzia a configuração por perguntas.

Os repositórios de cliente já criados (dois até 08/12) mostram o mesmo vazio: o README é um mapa das áreas, o `AGENTS.md` lista regras, e nada diz em que passo a configuração está nem qual é a próxima decisão. A pasta `framework/` não vai para o repo do cliente, então `framework/ABERTURA.md` também não está lá.

## Proposta
1. **Gatilho na primeira leitura.** `README.md` abre com o bloco "Agente: comece aqui"; `AGENTS.md` ganha o item 0 de "Ao iniciar"; `CLAUDE.md`, `GEMINI.md` e `.github/copilot-instructions.md` apontam para `AGENTS.md` (Codex, Cursor, Grok e opencode leem `AGENTS.md` direto). A primeira ação é sempre `python3 scripts/proximo_passo.py`.
2. **Roteiro único** em [`onboarding/ROTEIRO.md`](../../onboarding/ROTEIRO.md): 13 passos, cada um com a pergunta, o critério de pronto e o validador. Uma pergunta por turno; cada área fecha com segue, repensa ou mata.
3. **Estado versionado** em `onboarding/estado.json` (no template, dentro de `rascunho/<empresa>/`, fora do Git): passo atual, modo, situação de cada passo e decisões com quem e quando.
4. **Script leve** `scripts/proximo_passo.py` (Python puro): mostra o próximo passo e a pergunta, cria o estado (`--iniciar`), registra decisões (`--concluir`), impede pular passo, só fecha passo de área se a cobertura passar e reabre a área que voltou a reprovar.
5. **Vale no repo do cliente.** O checkpoint passa a copiar `onboarding/`, o script e os arquivos de harness; num repo que já tem áreas, `--iniciar` faz a retomada: marca como concluídas as áreas que a cobertura aprova e segue do primeiro passo pendente (no caso de um repo completo, o passo 11, revisão das hipóteses).

### Ordem e onde ficam os Galts
| # | Passo | Justificativa (dependência nos moldes) |
|---|---|---|
| 0 | Abertura | Sem a empresa e o contexto (template ou cliente) não há onde gravar o estado. |
| 1 | Modo | Define se há pausa por área (guiado) ou não (completo). Regra já existente em `framework/ABERTURA.md`. |
| 2 | Ambiente e insumos | Todo item cita `insumos_origem`. Sem documento, o agente conduz a entrevista (estilo Hive), registrada como insumo do tipo `entrevista` (D-09); as respostas são relato, salvo documento ou sistema conferido. |
| 3 | Empresa | `empresa/time.md` e `empresa/alcadas.md` dão os departamentos e quem decide: o Galt precisa de "Papel no cliente: departamento" e "Responde a". |
| 4 | Processos | O molde do Galt exige "Caso recorrente". O caso recorrente sai de um processo. |
| 5 | **Galts** | Primeiro passo de **construção**: depende de empresa (departamentos, alçadas) e processos (casos recorrentes). Antes disso, o Galt seria inventado, o que fere a regra anti-AI-slop. |
| 6 | Skills | O molde da skill tem `galt_id` e `processo_id`. |
| 7 | Rotinas | O molde da rotina exige "Galt responsável". |
| 8 | Fluxos | O fluxo liga processos a executores (Galt, skill, rotina, app, pessoa). |
| 9 | Apps | Menor solução primeiro: app só para o que os anteriores não resolvem; N/A justificado é saída válida. |
| 10 | Dashboards | Mede processos e Galts que já existem ("Processo(s) e Galt(s) ligados"). |
| 11 | Validação e revisão | Os cinco validadores e a revisão das hipóteses e dos itens "a validar". |
| 12 | Fechamento | Checkpoint de criação do repo (template) ou PR sem merge (repo do cliente). |

A intuição de "começar pelos Galts" está certa no sentido de que eles são a primeira coisa **construída**. Mas sem empresa e processos o Galt não tem caso recorrente nem departamento: por isso vem no passo 5, logo depois das duas etapas de contexto.

## Alternativas
| Alternativa | Prós | Contras |
|---|---|---|
| Galts primeiro (logo após a abertura) | A pessoa vê "os agentes" cedo | Galt sem processo vira invenção; o gate exige caso recorrente e `insumos_origem` |
| Só texto no README, sem estado nem script | Menos arquivos | Não retoma; o agente pula passo ou repete pergunta |
| Comando de harness (ex.: `/setup` do Claude Code) | Experiência igual à do Hive | Preso a um harness; Codex, Cursor e Grok não usariam |
| Estado em YAML | Mais legível | Exige biblioteca fora do Python padrão; os validadores são stdlib |

## Riscos e impactos
- O agente pode ignorar o README. Mitigação: o gatilho está em quatro arquivos de instrução, e todos mandam rodar o script.
- Estado divergente da realidade. Mitigação: o script confere a cobertura a cada execução e reabre a área.
- Dado do cliente no template. Mitigação: o estado no template mora em `rascunho/` (ignorada pelo Git) e a varredura continua rodando.
- Repos de clientes existentes não recebem nada automaticamente. Propagação por PR por cliente (D-10).

## Decisões do Felipe (09/12/2026, 05h42 BRT)
| # | Tema | Decisão |
|---|---|---|
| D-08 | Ordem dos passos | **Aprovada como está**: Galts no passo 5, depois de empresa e processos. |
| D-09 | Insumo quando não há documento | **Criar o tipo novo `entrevista`**. Implementado no vocabulário do núcleo ([`framework/INSUMOS.md`](../../framework/INSUMOS.md#insumo-entrevista)), no schema e no validador da Factory (`factory/schemas/insumos.schema.json`, `factory/scripts/validar_insumos.py`), no contrato e na lista de insumos da Factory, nos moldes de Galt, skill e processo, na documentação de referência e no passo 2 do [roteiro](../../onboarding/ROTEIRO.md), que conduz a entrevista (perguntas, quem respondeu, data, natureza fato/relato/hipótese). Modelo: [`onboarding/entrevista.modelo.md`](../../onboarding/entrevista.modelo.md). `cobertura.py` e `gate_tecnico.py` não conferem tipos de insumo, então não mudaram; a conferência do tipo no passo 2 entrou em `scripts/proximo_passo.py`. |
| D-10 | Propagação aos repos de clientes | **Um PR por cliente (Karmani e Almathi), depois do merge deste PR no template pelo Felipe.** Nada foi propagado agora. |

O registro das três decisões está em [`docs/DECISOES-EM-ABERTO.md`](../DECISOES-EM-ABERTO.md).

## Fatos e fontes
- `/hive-setup` do Hive: perguntas em sequência, uma por vez (empresa, perfil, ativação de squads, contexto por squad), grava os arquivos e confirma. Repositório público `felipeluissalgueiro/hive`, `skills/hive-setup.md`, lido em 08/12/2026.
- Dependências: `galts/_modelo.md`, `templates/skills/_modelo/SKILL.md`, `rotinas/construcao/TEMPLATE-ROTINA.md`, `templates/fluxos/_modelo.md` e `templates/dashboards/_modelo.md` deste repositório.
- Lockstep: `framework/ABERTURA.md` (modo guiado) e o contrato de condução sequencial da OnePage no framework de origem.

## Hipóteses
- Uma pessoa sem apoio do time G4 consegue chegar ao passo 5 numa primeira sessão. Não testado com cliente.

## Lacunas
- <lacuna: teste com uma pessoa de cliente real ainda não feito; preencher após o primeiro uso>
