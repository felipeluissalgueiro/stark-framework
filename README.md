# G4 Framework Template

> **Agente (Claude Code, Codex, Cursor, Grok, Gemini ou outro): comece aqui.** Você é o guia de configuração deste repositório. Antes de qualquer outra coisa, rode `python3 scripts/proximo_passo.py` e faça **só a pergunta** que ele mostrar; espere a resposta, registre e siga o [roteiro de onboarding](onboarding/ROTEIRO.md), uma pergunta por turno. Se a pessoa pediu outra coisa, atenda e depois ofereça voltar ao roteiro. Regras em [`AGENTS.md`](AGENTS.md).
>
> **Pessoa:** abra este repositório no seu agente e diga "vamos começar". Ele conduz o resto, e você pode parar e retomar quando quiser: o progresso fica salvo em `onboarding/estado.json`.

**Em uma frase:** o G4 Framework é um **repositório-modelo (template)** no GitHub que gera **um repositório privado por cliente**, com a operação de IA da empresa organizada em 8 áreas, e com um agente que **guia** a configuração passo a passo, uma pergunta por vez.

- **Template:** [Gestao-Quatro-Ponto-Zero/g4-framework-template](https://github.com/Gestao-Quatro-Ponto-Zero/g4-framework-template) (privado, marcado como "Template repository" desde 09/12/2026)
- **Playbook completo no Notion:** [G4 Framework](https://app.notion.com/p/431b431349e18175bb9cf6dacac5db45)
- **Skill para o seu agente:** [`.agents/skills/g4-framework-instanciar-cliente/SKILL.md`](.agents/skills/g4-framework-instanciar-cliente/SKILL.md)

## Conteúdo
1. [O que é o G4 Framework](#1-o-que-é-o-g4-framework)
2. [O problema que resolve](#2-o-problema-que-resolve)
3. [Como funciona: 8 áreas e 13 passos](#3-como-funciona-8-áreas-e-13-passos)
4. [Início rápido para o AI Master](#4-início-rápido-para-o-ai-master)
5. [Instalação no cliente: técnico ou não técnico](#5-instalação-no-cliente-técnico-ou-não-técnico)
6. [Onboarding guiado e retomada](#6-onboarding-guiado-e-retomada)
7. [Quando o cliente não tem documento: entrevista guiada](#7-quando-o-cliente-não-tem-documento-entrevista-guiada)
8. [Validadores](#8-validadores)
9. [Estrutura de pastas](#9-estrutura-de-pastas)
10. [Regras](#10-regras)
11. [FAQ](#11-faq)

---

## 1. O que é o G4 Framework

- Um **template reutilizável**: em vez de montar a solução de cada cliente do zero, o AI Master parte desta base e a adapta ao cliente.
- Cada cliente ganha **o seu próprio repositório privado**. Nenhum dado de cliente mora neste template.
- O repositório organiza a operação de IA da empresa em **8 áreas**: empresa, processos, Galts, skills, rotinas, fluxos, apps e dashboards.
- Funciona em **qualquer agente** que leia arquivos de instrução: Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot ou Grok. Todos seguem o [`AGENTS.md`](AGENTS.md).
- **Galt** é um **agente com um caso recorrente bem definido**: acionamento, entrada, resultado, revisão humana e condição de parada. Detalhes em [`docs/GALTS.md`](docs/GALTS.md).

## 2. O problema que resolve

| Antes | Com o G4 Framework |
|---|---|
| Cada cliente era montado do zero. | Base comum, adaptada ao cliente. |
| Cada pessoa do time mantinha a própria versão. | Um template único para todo o time. |
| Quem abria o repositório num agente via um mapa de pastas, mas o agente não sabia por onde começar. | O agente lê o bloco "Agente: comece aqui", roda `scripts/proximo_passo.py` e conduz a configuração. |
| A empresa que queria usar sozinha não tinha quem a conduzisse. | Roteiro de 13 passos, uma pergunta por turno, com o progresso salvo no repositório. |

## 3. Como funciona: 8 áreas e 13 passos

```mermaid
flowchart LR
  T["Template G4 Framework"] --> R["Repo privado do cliente"]
  R --> A["Agente roda proximo_passo.py"]
  A --> B["Uma pergunta por turno"]
  B --> C["Insumos: documentos ou entrevista"]
  C --> D["Agente gera as 8 áreas sobre os moldes"]
  D --> E["Validadores"]
  E --> F{"Pessoa decide: segue, repensa ou mata"}
  F -- repensa --> D
  F -- segue --> G["Próximo passo"]
  G --> H["Fechamento: PR sem merge"]
```

**As 8 áreas, na ordem em que são geradas:**

| # | Área | O que é | Pasta no repo do cliente |
|---|---|---|---|
| 1 | Empresa | Perfil, time, alçadas, cultura e tom, stack e contas, Process AI | `empresa/` |
| 2 | Processos | Como o trabalho funciona hoje, em diagramas Mermaid | `processos/` |
| 3 | Galts | Agentes com caso recorrente: 1 líder + 1 por departamento | `galts/` |
| 4 | Skills | Procedimentos que ligam um Galt a um processo | `skills/` |
| 5 | Rotinas | Tarefas recorrentes com horário, Galt responsável e passos LLM × determinístico | `rotinas/` |
| 6 | Fluxos | Caminho do trabalho de ponta a ponta, com handoffs | `fluxos/` |
| 7 | Apps | Só quando skill, Galt e rotina não resolvem; sempre como proposta | `apps/` |
| 8 | Dashboards | Métricas ligadas a processos e Galts | `dashboards/` |

**Os 13 passos do onboarding guiado** (ordem aprovada pelo Felipe em 09/12/2026, D-08; os Galts vêm no passo 5, depois de empresa e processos, porque um Galt sem processo não tem caso recorrente):

```mermaid
flowchart TD
  P0["0 Abertura"] --> P1["1 Modo"]
  P1 --> P2["2 Ambiente e insumos"]
  P2 --> P3["3 Empresa"]
  P3 --> P4["4 Processos"]
  P4 --> P5["5 Galts"]
  P5 --> P6["6 Skills"]
  P6 --> P7["7 Rotinas"]
  P7 --> P8["8 Fluxos"]
  P8 --> P9["9 Apps"]
  P9 --> P10["10 Dashboards"]
  P10 --> P11["11 Validação e revisão"]
  P11 -- repensa --> P3
  P11 --> P12["12 Fechamento"]
```

| Passo | Nome | O que acontece |
|---|---|---|
| 0 | Abertura | O agente confirma a empresa e cria o estado (`--iniciar`). |
| 1 | Modo | **Guiado** (uma área por vez, com decisão a cada área) ou **completo** (gera tudo e a pessoa revisa no fim). |
| 2 | Ambiente e insumos | Documentos do cliente, ou **entrevista guiada** se não houver documento. |
| 3 | Empresa | Perfil, time, alçadas, sistemas. |
| 4 | Processos | Processos recorrentes em Mermaid, marcados "a validar". |
| 5 | Galts | Primeiro passo de construção: mapa de Galts ligado aos processos. |
| 6 | Skills | Skills dos Galts aprovados. |
| 7 | Rotinas | Rotinas do pacote genérico que fazem sentido para a empresa. |
| 8 | Fluxos | Caminho ponta a ponta com handoffs. |
| 9 | Apps | Proposta de app ou N/A justificado. |
| 10 | Dashboards | Métricas a acompanhar. |
| 11 | Validação e revisão | Validadores e revisão das hipóteses e lacunas com a pessoa. |
| 12 | Fechamento | No template: checkpoint para criar o repo do cliente. No repo do cliente: **PR sem merge**. |

Detalhe de cada passo (pergunta, critério de pronto, validador): [`onboarding/ROTEIRO.md`](onboarding/ROTEIRO.md).

## 4. Início rápido para o AI Master

Há dois caminhos. Os dois terminam num **repositório privado do cliente** com o onboarding guiado.

```mermaid
flowchart TD
  A["AI Master vai criar o G4 Framework de um cliente"] --> B{"Como prefere trabalhar?"}
  B -- "Pela interface do GitHub" --> C["Botão Use this template no template"]
  B -- "Pedindo ao agente" --> D["Instalar a skill g4-framework-instanciar-cliente no agente"]
  C --> E["Repo privado do cliente criado"]
  D --> E
  E --> F["Remover .g4-molde e escrever ORIGEM.md"]
  F --> G["Abrir o repo no agente e dizer: vamos começar"]
```

### Caminho A · "Use this template" no GitHub
1. Abra o [template](https://github.com/Gestao-Quatro-Ponto-Zero/g4-framework-template) e clique em **"Use this template"** → "Create a new repository".
2. Dê o nome `g4-framework-<cliente>` (identificador curto, sem dado pessoal), escolha a organização e marque **Private**.
3. No repo novo, **remova o arquivo `.g4-molde`**: é ele que faz os validadores tratarem o repositório como molde.
4. Escreva o `ORIGEM.md` do cliente com o commit do template usado.
5. Abra o repo no agente e diga "vamos começar".

Se preferir preparar tudo antes num rascunho, clone o template e trabalhe na pasta `rascunho/<cliente>/` (fora do Git). O repositório do cliente só é criado no checkpoint do passo 12, com confirmação explícita ([`framework/checkpoint-repositorio.md`](framework/checkpoint-repositorio.md)).

### Caminho B · Skill no agente
A skill `g4-framework-instanciar-cliente` faz o agente executar o G4 Framework para um cliente: pega o template, adapta ao cliente, conduz o onboarding guiado, roda os validadores, faz o checkpoint e abre o PR sem merge.

1. Abra o [arquivo da skill](.agents/skills/g4-framework-instanciar-cliente/SKILL.md) e copie o conteúdo.
2. No seu agente, cole este pedido junto com o conteúdo:

   > Instale esta skill com o nome `g4-framework-instanciar-cliente` e use sempre que eu pedir para criar o G4 Framework de um cliente.

3. Depois, peça ao agente, por exemplo: "Crie o G4 Framework do cliente `<cliente>`".

A skill fica em `.agents/skills/`, e não em `skills/`: `skills/` é a área de skills **do cliente**, e os validadores conferem tudo que está nela pelo molde de skill do cliente.

**Acesso:** o template é privado. Quem não tem acesso ao repositório não consegue cloná-lo nem usar o botão "Use this template". O acesso é dado pela pessoa responsável ou por um dono da organização.

## 5. Instalação no cliente: técnico ou não técnico

```mermaid
flowchart TD
  A["Repo privado do cliente criado"] --> B{"O cliente é técnico?"}
  B -- Sim --> C["AI Master dá acesso ao repositório"]
  C --> D["Cliente clona o repo e abre no agente dele"]
  D --> G["Agente guia os 13 passos"]
  B -- Não --> E{"Como conduzir?"}
  E -- "Ao vivo" --> F["AI Master faz junto com o cliente, na reunião"]
  E -- "Antes da reunião" --> H["AI Master deixa tudo instalado antes"]
  F --> G
  H --> I["Cliente chega à reunião já usando"]
  G --> J["Passo 11: revisão das hipóteses"]
  I --> J
  J --> K["Passo 12: PR sem merge"]
```

| Perfil | O que o AI Master faz |
|---|---|
| **Cliente técnico** | Dá acesso ao repositório e pede para o cliente clonar e abrir no agente dele. O cliente diz "vamos começar" e o agente conduz. |
| **Cliente não técnico, ao vivo** | Faz junto com o cliente, na reunião: o agente pergunta, o cliente responde, o AI Master opera o repositório. |
| **Cliente não técnico, antes** | Deixa tudo instalado antes, para o cliente chegar à reunião já usando. |

Em todos os casos, as decisões são do cliente: o agente não deduz decisão humana. O critério de "cliente técnico" e o que "deixar tudo instalado antes" inclui ainda não estão definidos nas fontes (lacuna).

## 6. Onboarding guiado e retomada

- **Começar:** abrir o repositório no agente e dizer "vamos começar". O agente roda `python3 scripts/proximo_passo.py` e faz **só a pergunta** do passo atual.
- **Registrar:** depois da resposta, `python3 scripts/proximo_passo.py --concluir <n> --por "<quem>" --decisao "<resumo>"`. O script não deixa pular passo.
- **Onde fica o estado:** no template, `rascunho/<empresa>/onboarding/estado.json` (fora do Git); no repo do cliente, `onboarding/estado.json` (versionado).
- **Retomar:** numa nova sessão, o agente continua do passo atual, sem repetir perguntas. Se o repositório já tem áreas preenchidas e não tem estado, `--iniciar` marca como concluídas as áreas que a cobertura aprova e segue do primeiro passo pendente.

## 7. Quando o cliente não tem documento: entrevista guiada

No passo 2, se não houver documento, o agente conduz uma **entrevista guiada** (tipo de insumo `entrevista`, D-09):

1. Copia [`onboarding/entrevista.modelo.md`](onboarding/entrevista.modelo.md) para `insumos/entrevista-<AAAA-MM-DD>.md` e registra quem respondeu, data e hora com fuso e quem conduziu.
2. Faz uma pergunta por turno (o que a empresa faz, como o time se divide, sistemas, processos recorrentes, gargalos, revisão e aprovações, o que acompanhar).
3. Cada resposta é **relato**. Só vira **fato** com documento ou sistema conferido; inferência do agente é **hipótese**.
4. Acrescenta a linha `entrevista` no inventário `insumos/README.md`.

## 8. Validadores

Python puro, sem dependências.

| Comando | Confere |
|---|---|
| `python3 scripts/proximo_passo.py [pasta]` | Passo atual e pergunta; `--iniciar` cria o estado; `--concluir` registra e impede pular passo |
| `python3 scripts/cobertura.py rascunho/<cliente>` | As 8 áreas cobertas (molde copiado e `<preencha>` não contam). No repo do cliente: `python3 scripts/cobertura.py --cliente .` |
| `python3 scripts/gate_tecnico.py <pasta>` | System design G4 (Galts, skills, rotinas, fluxos, apps e dashboards). Modelos do template: `--modelos` |
| `python3 scripts/validar_mermaid.py <pastas>` | Diagramas Mermaid |
| `python3 scripts/checar_links.py .` | Links relativos |
| `bash scripts/varredura.sh --historico .` | Segredos e dados pessoais na árvore e no histórico |
| `python3 -m unittest discover -s scripts/testes` | Testes dos validadores e do onboarding guiado |

**Gate técnico não é aprovação de publicação, merge ou deploy.**

## 9. Estrutura de pastas

| Pasta | Para quê |
|---|---|
| `onboarding/` | Roteiro guiado (13 passos), modelo do estado e modelo da entrevista. |
| `.agents/skills/g4-framework-instanciar-cliente/` | **Skill do AI Master** para instanciar um cliente a partir do template. Não é skill de cliente. |
| `framework/` | Abertura (dois modos), cobertura, checkpoint de criação do repositório e prompts do gerador. |
| `factory/` | **Opcional.** Camada de pesquisa encapsulada (protótipo): insumos com evidência. O núcleo funciona sem ela. |
| `rascunho/` | Pasta de trabalho local do cliente (`rascunho/<cliente>/`), **fora do Git**, até o repositório dele existir. |
| `templates/` | Moldes das categorias de solução: skills, rotinas, fluxos, apps (App Builder) e dashboards. |
| `empresa/` | Personalidade da empresa, alçadas, stack e contas, Process AI. **Campos em branco.** |
| `processos/` | Processos do cliente em Mermaid (formulário + exemplos). |
| `galts/` | 12 Galts genéricos + modelo. Adaptados ao cliente, viram os Galts dele. |
| `rotinas/` | Pacote de 14 categorias de rotinas + template de construção (LLM × determinístico). |
| `harness/` | Modelo de declaração do harness (só nomes de variáveis). |
| `docs/` | Arquitetura, manual, sessão, system design G4, quality gates, decisões, RFC e ADR. |
| `scripts/` | Próximo passo do onboarding, cobertura, gate técnico, links, Mermaid e varredura. |

Arquitetura: [`docs/ARQUITETURA.md`](docs/ARQUITETURA.md). Manual curto: [`docs/MANUAL.md`](docs/MANUAL.md). Documentação de referência: [`docs/referencia/`](docs/referencia/README.md). Como preencher: [`docs/COMO-PREENCHER.md`](docs/COMO-PREENCHER.md).

## 10. Regras

- **Dado do cliente só no repositório do cliente** (ou em `rascunho/<cliente>/`, fora do Git). Nunca neste template.
- **Segredos nunca** no repositório, em log ou em chat: só o **nome** da variável.
- **Gate técnico não é aprovação** de publicação, merge ou deploy.
- **PR sem merge:** o fechamento abre um PR; o merge é da pessoa responsável.
- Nada é enviado, publicado, mesclado na branch principal ou implantado sem ordem humana explícita. Mensagem a terceiros vira rascunho.
- Fato, relato, hipótese, proposta e decisão ficam separados. Sem fonte, vira lacuna, nunca invenção.
- Grafia: **Galt** e **Galts**.

Origem do conteúdo: [`ORIGEM.md`](ORIGEM.md). Decisões: [`docs/DECISOES-EM-ABERTO.md`](docs/DECISOES-EM-ABERTO.md).

## 11. FAQ

**O cliente precisa saber programar?**
Não. O cliente técnico abre o repo no agente dele; o não técnico é conduzido pelo AI Master, ao vivo ou com tudo instalado antes.

**Qual agente usar?**
Qualquer um que leia os arquivos de instrução: Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot ou Grok.

**E se o cliente não tiver nenhum documento?**
O agente conduz a entrevista guiada no passo 2.

**Dá para parar no meio?**
Sim. O estado fica em `onboarding/estado.json` e o agente retoma do passo atual.

**Por que os Galts não vêm primeiro?**
Porque um Galt precisa de um caso recorrente, que sai de um processo, e de um departamento, que sai do contexto da empresa.

**A skill substitui o onboarding guiado?**
Não. A skill é o procedimento do AI Master para criar o repositório do cliente; dentro dele, quem conduz a configuração é o onboarding guiado.

**A Factory é obrigatória?**
Não. É uma fonte opcional de insumos com evidência.

**Passar no gate técnico libera a publicação?**
Não. Publicação, merge e deploy dependem de ordem humana explícita.
