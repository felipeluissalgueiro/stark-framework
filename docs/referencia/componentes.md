# Componentes

Uma seção por pasta. Para cada uma: responsabilidade, arquivos principais, entradas → processamento → saídas, invariantes, armadilhas e referências. Tudo aqui é **fato** com fonte no caminho citado (conferido em `e5bed1d`), salvo quando marcado como lacuna ou proposta.

Regra de escrita desta pasta: o núcleo não aponta para `factory/` por link Markdown (o teste `NucleoSemFactory` em `scripts/testes/test_validadores.py` reprova). Caminhos da Factory aparecem só como texto.

## Visão geral
| Componente | Papel em uma frase | Quem usa |
|---|---|---|
| `framework/` | Abre a sessão, define insumos, ordem das áreas, método de decisão, prompts do gerador e o checkpoint de criação do repositório | LLM do Framework |
| `templates/` | Moldes das seis categorias de solução | LLM do Framework |
| `galts/` | 12 Galts genéricos (personas) e o modelo | LLM do Framework e harness |
| `rotinas/` | Pacote de 14 categorias de rotina e o método de construção | LLM do Framework |
| `processos/` | Retrato de como o trabalho funciona hoje, em Mermaid | LLM do Framework |
| `empresa/` | Personalidade da empresa-cliente: perfil, CEO, time, cultura, alçadas, stack, Process AI | Todos os Galts |
| `rascunho/` | Pasta de trabalho local `rascunho/<cliente>/`, fora do Git, até o repositório do cliente existir | LLM do Framework |
| `harness/` | Modelo de declaração do ambiente de execução | Harness |
| `scripts/` | Validadores determinísticos e seus testes | Pessoa revisora, CI |
| `ci/` | Workflow de verificações (ainda não ativado) | GitHub Actions |
| `docs/` | Arquitetura, manual, contratos, system design, quality gates, decisões | Todos |
| `factory/` (opcional) | Camada de pesquisa em protótipo: documentos → `insumos.json` com evidência via JEV | Factory |

---

## `framework/`: abertura, insumos, geração e entrega
- **Responsabilidade:** conduzir a construção da solução de um cliente do início ao checkpoint final. Fonte: [`framework/README.md`](../../framework/README.md).
- **Arquivos:** [`ABERTURA.md`](../../framework/ABERTURA.md), [`INSUMOS.md`](../../framework/INSUMOS.md), [`COBERTURA.md`](../../framework/COBERTURA.md), [`checkpoint-repositorio.md`](../../framework/checkpoint-repositorio.md), [`metodo/METODO-SKILL-GALT-APP.md`](../../framework/metodo/METODO-SKILL-GALT-APP.md), [`gerador/README.md`](../../framework/gerador/README.md) e sete prompts em `gerador/prompts/` (`base`, `processos`, `galts`, `skills`, `rotinas-fluxos`, `apps`, `dashboards`).
- **Entradas:** identificador do cliente (slug, sem dado pessoal); documentos do cliente em `rascunho/<cliente>/insumos/`; opcionalmente a saída da Factory copiada em `rascunho/<cliente>/factory-saida/insumos.json`; templates.
- **Processamento:**
  1. Confirma o cliente e cria a pasta de trabalho `rascunho/<cliente>/`.
  2. **Pergunta o modo primeiro**, em uma pergunta de múltipla escolha: criação completa ou entrega guiada (lockstep). Registra a escolha.
  3. Só depois levanta os insumos: os documentos trazidos pelo usuário; a Factory é oferecida se a pasta existir no checkout. Sem nenhum insumo, registra lacuna e pergunta.
  4. Percorre as áreas na ordem fixa: empresa → processos → Galts → skills → rotinas → fluxos → apps → dashboards.
  5. No modo guiado, cada área segue **artefato → grill → uma decisão → registro → segue / repensa / mata**, com no máximo cerca de 6 perguntas por área.
  6. Aplica as regras anti-AI-slop de `gerador/prompts/base.md` e o método da menor solução (`metodo/`) nos dois modos.
  7. Chega ao checkpoint uniforme: resumo por área e "Posso criar o repositório do cliente?".
- **Saídas:** arquivos por área em `rascunho/<cliente>/` (mesma estrutura do repositório do cliente); registro do modo e das decisões no estado da sessão; repositório do cliente somente após confirmação explícita, quando o conteúdo de `rascunho/<cliente>/` é levado para ele.
- **Invariantes:** nenhuma aprovação em lote; o agente não deduz decisão humana; gerar tudo no modo completo não autoriza criar o repositório; criar o repositório não autoriza convidar pessoas, mudar permissões, publicar, fazer merge, deploy ou envio; o núcleo não depende de `factory/`.
- **Armadilhas:** silêncio, "ok, depois vejo" ou resposta ambígua **não** é confirmação; a opção "template" do GitHub está ligada desde 09/12/2026 (D-04): "criar a partir do template" pode ser o botão "Use this template" ou a cópia limpa do commit do template.

## `templates/`: seis categorias de solução
- **Responsabilidade:** moldes sobre os quais o LLM do Framework gera. Fonte: [`templates/README.md`](../../templates/README.md).
- **Categorias e destino no repositório do cliente:**
  | # | Categoria | Molde | No cliente |
  |---|---|---|---|
  | 1 | Galts (personas) | [`galts/_modelo.md`](../../galts/_modelo.md) e os 12 genéricos | `galts/<id>.md` |
  | 2 | Skills | [`templates/skills/_modelo/SKILL.md`](../../templates/skills/_modelo/SKILL.md) | `skills/<id>/SKILL.md` |
  | 3 | Rotinas | [`templates/rotinas/README.md`](../../templates/rotinas/README.md) e `rotinas/construcao/TEMPLATE-ROTINA.md` | `rotinas/<id>.md` |
  | 4 | Fluxos | [`templates/fluxos/_modelo.md`](../../templates/fluxos/_modelo.md) | `fluxos/<id>.md` |
  | 5 | Apps | [`templates/apps/app-builder/`](../../templates/apps/app-builder/00-LEIA-ME-modelo.md) (LEIA-ME, briefing, PRD, RFC por tema, ADR de stack) | `apps/<id>/` |
  | 6 | Dashboards | [`templates/dashboards/_modelo.md`](../../templates/dashboards/_modelo.md) | `dashboards/<id>.md` |
- **Regras comuns:** ancorado nos insumos (`insumos_origem` ≥ 1 e `evidencia`), hipótese marcada (`hipotese: true`), nada inventado, lacuna explícita, menor solução primeiro, gate técnico.
- **Seções obrigatórias conferidas pelo gate técnico** (`scripts/gate_tecnico.py`):
  | Item | Seções exigidas |
  |---|---|
  | Skill | Quando usar (gatilho), Entradas, Passo a passo, Saída verificável, Limites, Diagrama, Fatos e fontes, Hipóteses, Lacunas |
  | Dashboard | Métricas, Narrativa, Regras do system design G4, Fatos e fontes, Hipóteses, Lacunas, e a menção a `@g4ai/ds` |
  | Fluxo | Etapas, Handoffs, Diagrama, Parada e escalonamento, Fatos e fontes, Hipóteses, Lacunas |
  | Rotina | 1. Identidade, 2. Gatilho, 3. Passos classificados, 4. Envio e efeitos externos, 5. Fluxograma, 6. Critérios de pronto, 7. Ligações com as seis categorias, as três comuns, e os campos "Problema escrito" e "Galt responsável" |
  | App | `00-LEIA-ME`, `01-briefing`, `02-prd` (com RNF-DS citando `@g4ai/ds` e RNF-SEG), `03-rfc`, `04-adr-stack`, cada um com suas seções e as três comuns |
  | Galt | Caso recorrente, Acionamento, Entradas e fontes, Resultado, Papel no cliente, Responde a, Revisão humana, Parada / escalonamento, Limites, `insumos_origem`, `hipotese`; sem `<preencha>` no cliente |
- **Quando nenhum template serve:** seguir [`templates/_novo-template.md`](../../templates/_novo-template.md); o template novo entra por PR neste repositório antes de ser usado no cliente.

## `galts/`: Galts genéricos
- **Responsabilidade:** 12 Galts genéricos (personas) e o modelo. Fonte: [`galts/README.md`](../../galts/README.md) e [`docs/GALTS.md`](../GALTS.md).
  | Galt | Missão |
  |---|---|
  | Coordenador | Orquestrar contexto, prioridades e continuidade; briefing, responsáveis, bloqueios e próximo passo |
  | Processos | Mapear o trabalho atual e exceções; SOP com entradas, saídas, dono e aceite |
  | Requisitos | Requisitos, histórias e critérios de aceite a partir de um problema escrito |
  | Arquiteto | Arquitetura, contratos, alternativas, riscos e gate técnico |
  | Construtor | Implementar conforme contrato, com testes proporcionais e documentação |
  | Qualidade | Validar comportamento e regressões; fidelidade e repetibilidade |
  | Segurança e dados | Acesso e fronteiras de dados; riscos e controles |
  | Documentador | Manual, contratos e referências de versão |
  | Conhecimento | Fontes, versões e aprendizados com proveniência |
  | Adoção | Autonomia e uso recorrente, com evidência de uso independente |
  | Pesquisa do cliente | Necessidades e fricções (Working Backwards) |
  | Comunicação e relacionamento | Jornadas e mensagens, sempre como rascunho |
- **Campos do modelo** ([`galts/_modelo.md`](../../galts/_modelo.md)): ID (`galt-<slug>`), Missão, Caso recorrente, Acionamento, Entradas e fontes, Resultado, Papel no cliente (especialista, líder ou departamento), Responde a, Tipo (LLM, determinístico, híbrido), Revisão humana, Parada / escalonamento, Limites, Contexto da empresa que lê, `insumos_origem` / evidência, `hipotese`.
- **Convenção no cliente:** 1 Galt líder (molde do Coordenador) + 1 Galt por departamento (`responde_a` = líder); os genéricos são especialistas acionados pelo líder, sem rodada de todos.
- **Cadeia:** Coordenador aciona todos; Arquiteto aciona Requisitos, Construtor, Qualidade, Segurança e dados e Documentador; Processos aciona Pesquisa do cliente e Conhecimento; Adoção aciona Comunicação. Handoff segue [`docs/SESSAO.md`](../SESSAO.md#handoff).
- **Armadilha:** os modelos ainda têm `<preencha>` em Caso recorrente e Entradas; por isso `gate_tecnico.py .` na raiz do template reprova os 12 Galts, os arquivos de `empresa/` e as 14 rotinas de `rotinas/pacote-generico/` (esperado, porque são moldes). Para o template, usar `--modelos`.

## `rotinas/`: pacote genérico e construção
- **Responsabilidade:** 14 categorias adaptáveis de rotina e o método para construir uma rotina separando LLM de passo determinístico. Fonte: [`rotinas/README.md`](../../rotinas/README.md) e [`rotinas/catalogo.md`](../../rotinas/catalogo.md).
- **Regra:** determinístico por padrão; LLM só onde há linguagem ou julgamento; envio sempre com aprovação.
- **Catálogo:** 01 abertura e planejamento; 02 radar de agenda; 03 caixa de entrada; 04 registros de clientes; 05 entregas e projetos; 06 planilhas e espelhos; 07 memória e backup; 08 resumos semanais; 09 monitor de mensageria e atrito; 10 cobrança e follow-up; 11 pós-reunião; 12 watchers determinísticos; 13 boas-vindas e onboarding; 14 suporte e bugs. Cada uma tem um Galt responsável (`galt-*`) e Galts de apoio.
- **Construção:** [`TEMPLATE-ROTINA.md`](../../rotinas/construcao/TEMPLATE-ROTINA.md) e [`DECISAO-LLM-OU-WORKFLOW.md`](../../rotinas/construcao/DECISAO-LLM-OU-WORKFLOW.md). Quatro exemplos no padrão novo em `rotinas/construcao/exemplos/`: pós-reunião, follow-up de clientes, secretária de mensageria e monitor de bugs.
- **Origem:** inventário de 42 rotinas de bots operacionais agrupadas em 14 categorias; rotinas temporárias, específicas ou fora do contexto de empresa ficaram de fora.

## `processos/`: retrato do trabalho atual
- **Responsabilidade:** sétima área; descreve como o trabalho funciona **hoje**, sem a solução. Fonte: [`processos/README.md`](../../processos/README.md).
- **Fontes:** formulário de processos (perguntas em [`formulario-modelo.md`](../../processos/formulario-modelo.md)) e onboarding; aprofundamento e Process AI complementam. Divergência entre fontes vira lacuna.
- **Saída no cliente:** `processos/proc-<area>-NN.md`, um por processo, e um `processos/README.md` com índice por área.
- **Validação:** `scripts/validar_mermaid.py` exige ao menos um bloco Mermaid por arquivo de processo (exceto README e formulário).

## `empresa/`: personalidade da empresa
- **Responsabilidade:** dar aos Galts quem é a empresa, quem decide e como falar. No template, tudo em branco (`<preencha: ...>`). Fonte: [`empresa/README.md`](../../empresa/README.md).
- **Ordem de preenchimento:** `perfil.md` → `ceo.md` → `time.md` → `pessoas/` → `cultura-e-tom.md` → `alcadas.md` → `process-ai/`; além de `stack-e-contas.md`.
- **Pontos de contrato:** [`alcadas.md`](../../empresa/alcadas.md) (sem dono preenchido, o efeito externo não acontece); [`stack-e-contas.md`](../../empresa/stack-e-contas.md) (sistemas, papel da conta e **nome** da variável; base de `sistemas_cliente`); `pessoas/_modelo.md` (só papel, rotina, ferramentas e dores; contatos fora do repositório); `process-ai/` (estudo, dores, processos e fontes).

## `rascunho/`: pasta de trabalho do cliente
- **Responsabilidade:** guardar `rascunho/<cliente>/` antes de o repositório do cliente existir. Fonte: `rascunho/README.md` (texto, sem link: a pasta é ignorada nas cópias de teste) e [`checkpoint-repositorio.md`](../../framework/checkpoint-repositorio.md#pasta-de-trabalho-antes-de-o-repositório-do-cliente-existir).
- **Estrutura:** `insumos/`, `factory-saida/` (opcional), `empresa/`, `processos/`, `galts/`, `skills/`, `rotinas/`, `fluxos/`, `apps/`, `dashboards/`.
- **Invariantes:** ignorada pelo Git (só o README é versionado); um cliente por subpasta; nenhum segredo, só nomes de variáveis.
- **Marcador de molde:** o template tem o arquivo `.g4-molde` na raiz, usado pelos validadores para reconhecer o molde. Ao criar o repositório do cliente por cópia, remover `.g4-molde`.

## `harness/`: declaração do ambiente
- **Responsabilidade:** modelo [`contexto.modelo.yaml`](../../harness/contexto.modelo.yaml) com nome do harness, modelo de LLM, cliente, caminho dos insumos, **nomes** de variáveis (`JEV_API_KEY`, `LLM_API_KEY`), capacidades (`ler_documentos`, `criar_repositorio`, `enviar_mensagem`) e fuso.
- **Invariante:** nunca o valor de uma credencial; `enviar_mensagem: true` não dispensa ordem humana.

## `scripts/`: validadores determinísticos
| Script | Confere | Saída |
|---|---|---|
| `varredura.sh [--historico] [pasta]` | Segredos e dados pessoais na árvore; com `--historico` (antes ou depois da pasta), em todas as versões de todos os commits e nos metadados de autor | Mostra arquivo, linha e tipo, nunca o valor; autor gera só **aviso** com e-mail mascarado; 0 sem achados, 1 com achados |
| `checar_links.py [pasta]` | Links relativos dos `.md`; ignora externos, âncoras e placeholders com `<` | 0 / 1 |
| `validar_mermaid.py <arquivo-ou-pasta>...` | Blocos começam com `flowchart TD`/`LR`; sem `click`, links, HTML nem diretivas; processos exigem diagrama | 0 / 1 (2 sem argumento) |
| `cobertura.py [--molde <template> \| --cliente] <pasta-de-trabalho>` | Cada área tem item válido (não é cópia de molde, não tem `<preencha`, tem a estrutura mínima da área e conteúdo de verdade; lacuna explícita conta como tratada) e nenhum pendente, ou `NA.md` com motivo, evidência e quem decidiu. Modo molde × cliente detectado pelo marcador `.g4-molde` na raiz (não pela pasta `templates/`) ou forçado por `--molde`/`--cliente`. Mostra `lacunas: <n> de <m> campo(s)` por área; acima de 50% de campos em lacuna válida, a área sai como `[COBERTA COM LACUNAS]` (aviso, sem bloquear). Fachadas ("a definir", "tbd", "pendente" etc.) deixam o campo pendente; `<lacuna>` e `(lacuna)` soltos, sem motivo, não contam. Detalhes: [`contratos.md`](contratos.md#5-cobertura) | 0 / 1 |
| `gate_tecnico.py --modelos`, `<pasta-do-cliente>`, `apps/<id>` ou `--app <pasta>` | Seções obrigatórias de apps, skills, dashboards, fluxos, Galts e rotinas; campos dos Galts; `<preencha` em todas as áreas da cobertura no cliente. Sempre ignora `_modelo*`, `TEMPLATE-*`, `*-modelo.md` e `NA.md`; `README.md`, `catalogo.md` e `exemplos/` só são ignorados quando a pasta validada é o molde (tem `.g4-molde`), então no repo do cliente esses arquivos com `<preencha>` reprovam; Mermaid; padrões de credencial. Pasta sem nada reconhecível é REPROVADA | 0 / 1 (2 sem argumento) |
| `testes/test_validadores.py` | 39 testes (`unittest`) dos próprios validadores, incluindo "núcleo sem Factory" e a varredura | 0 / 1 |
| `factory/scripts/validar_insumos.py <insumos.json>` | Invariantes de `factory.insumos.v1` (só se a Factory for usada) | 0 / 1 |

- **Invariantes:** Python 3 puro, sem instalar nada; nenhum script imprime valor de segredo; nenhum validador do núcleo depende de `factory/`.

## `ci/`: verificações
- **Arquivo:** [`ci/verificacoes.yml`](../../ci/verificacoes.yml). Em `pull_request` e em `push` fora da `main`: varredura com histórico, gitleaks 8.18.4, links, Mermaid em `processos/ templates/ framework/ rotinas/ docs/ galts/`, exemplo da Factory, testes dos validadores e gate nos modelos.
- **Estado:** pendente de ativação (D-06); precisa ser movido para `.github/workflows/` por quem tem permissão de workflow. Até lá, os mesmos comandos rodam localmente (ver [`operacao.md`](operacao.md)).

## `docs/`: documentação de referência
| Arquivo | Assunto |
|---|---|
| [`ARQUITETURA.md`](../ARQUITETURA.md) | Arquitetura v5: decidido, proposta, diagrama e camadas de execução |
| [`MANUAL.md`](../MANUAL.md) | Manual curto e tabela de validadores |
| [`COMO-PREENCHER.md`](../COMO-PREENCHER.md) | Passo a passo depois das reuniões |
| [`SESSAO.md`](../SESSAO.md) | Contrato de sessão e de comunicação |
| [`GALTS.md`](../GALTS.md) | Definição dos Galts e grafia decidida |
| [`HARNESS.md`](../HARNESS.md) | Portabilidade e credenciais |
| [`SYSTEM-DESIGN-G4.md`](../SYSTEM-DESIGN-G4.md) | Gate técnico de apps e dashboards, `@g4ai/ds` e stack do App Builder |
| [`QUALITY-GATES.md`](../QUALITY-GATES.md) | 17 famílias de quality gate |
| [`WORKING-BACKWARDS.md`](../WORKING-BACKWARDS.md) | Método Working Backwards aplicado |
| [`DECISOES-EM-ABERTO.md`](../DECISOES-EM-ABERTO.md) | Decisões e pendências D-01 a D-07 |
| [`adr/`](../adr/README.md), [`rfc/`](../rfc/README.md) | Registro de ADR (decisão de arquitetura) e RFC (proposta antes da decisão), cada um com modelo; nenhum ADR ou RFC registrado ainda |
| [`RUNTIME-PENDENTE.md`](../RUNTIME-PENDENTE.md) | O que já está no template e o que ainda não foi importado |
| [`referencia/`](README.md) | Esta documentação completa |
| [`diagramas/`](../diagramas/arquitetura.md) | Fonte única dos diagramas consolidados |

## `factory/` (opcional): camada de pesquisa em protótipo
- **Responsabilidade:** ler os documentos do cliente e entregar **insumos com evidência**. Não gera nada. O núcleo funciona se a pasta for removida. Fonte: `factory/README.md` (texto, sem link, por regra do núcleo).
- **Arquivos:** `factory/README.md`, `factory/CONTRATO-SAIDA.md`, `factory/insumos/README.md`, `factory/jev/README.md`, `factory/jev/perguntas.json`, `factory/jev/travas.md`, `factory/prompts/extrair-dores.md`, `factory/schemas/insumos.schema.json`, `factory/scripts/validar_insumos.py`, `factory/exemplos/insumos-exemplo.json`.
- **Entradas:** insumos do tipo `venda`, `onboarding`, `aprofundamento`, `process_ai`, `formulario_processos` e `entrevista`, cada um com `situacao` `presente`, `ausente` ou `sem_acesso`; nunca no template (o `.gitignore` bloqueia `factory/insumos/*/` e `factory/saida/`).
- **Processamento:** inventário dos insumos (ordem `aprofundamento` → `onboarding` → `venda` → `process_ai` → `formulario_processos` → `entrevista`); extração de dores e processos por prompt; se houver JEV, oito perguntas tipadas (Q1–Q8) por fatia de 28 KiB (máximo 29 KiB, até 12 fatias) para nenhuma chamada passar de 32 KiB; travas T1–T6; validação.
- **Saída:** `insumos.json` versão `factory.insumos.v1`, copiado para `rascunho/<cliente>/factory-saida/` (ver [`contratos.md`](contratos.md#1-insumos-e-saída-da-factory-factoryinsumosv1)).
- **JEV:** modelo de decisão, não de chat; até 8 perguntas e 32 KiB por chamada; credencial pela variável `JEV_API_KEY`. Sem a variável, `jev.situacao = "indisponivel"` e a Factory roda só a extração por prompt. Cliente HTTP não implementado.
- **Travas (`factory/jev/travas.md`):**
  | Trava | Condição | Efeito |
  |---|---|---|
  | T1 | Sem quadro ou cadastro compartilhado (Q5 = "não") | Não sugerir app novo |
  | T2 | Dado sensível ou sem autorização (Q6) | Bloquear construção; no máximo mockup com dado fictício |
  | T3 | Confiança < 0,6 ou diferença < 0,1 entre as duas opções | `valor = null`, decisão humana |
  | T4 | "não identificado nas transcrições" | Vira lacuna |
  | T5 | `cobertura` < 1 | Registrar documentos que ficaram de fora |
  | T6 | Catálogo de templates já cobre | O catálogo vence |
