# Decisões

Registro das decisões que moldam o template, com a fonte. Racional histórico só aparece quando há fonte; o que não tem fonte fica como lacuna.

## Decididas (fato)
| # | Decisão | Motivo registrado | Alternativa descartada | Fonte |
|---|---|---|---|---|
| A-01 | Abertura pergunta o modo: criação completa ou entrega guiada em lockstep | Método do Dev Workflow: uma decisão por turno no modo guiado | Gerar sem perguntar | [`framework/ABERTURA.md`](../../framework/ABERTURA.md) |
| A-02 | Repositório do cliente só nasce no checkpoint final, com confirmação explícita, igual nos dois modos | Evitar falsa segurança e criação sem revisão | Criar no início da sessão | [`framework/checkpoint-repositorio.md`](../../framework/checkpoint-repositorio.md) |
| A-03 | Seis categorias de template: Galts, skills, rotinas, fluxos, apps e dashboards | Cobrir os tipos de solução do método | Sem fonte para alternativas | [`templates/README.md`](../../templates/README.md) |
| A-04 | Galts são as próprias personas adaptadas ao cliente; os modelos de `galts/` viram os Galts do cliente | Evitar duas representações do mesmo agente | Pasta separada de personas e de Galts | [`docs/ARQUITETURA.md`](../ARQUITETURA.md) |
| A-05 | Processos do cliente são a sétima área, em Mermaid, vindos do formulário e do onboarding | Base de todas as soluções | Sem fonte | [`processos/README.md`](../../processos/README.md) |
| A-06 | Factory é camada de pesquisa **opcional**, isolada e em protótipo; não gera nada; o núcleo funciona sem ela | Separar evidência de geração e não fazer da JEV pré-requisito | Factory geradora (modelo anterior da G4 Factory); Factory obrigatória | [`framework/INSUMOS.md`](../../framework/INSUMOS.md), `factory/README.md` |
| A-07 | Quem gera é o LLM do Framework, em cima dos templates; se nada servir, cria template novo por PR | Reuso e padrão único | Geração livre | [`framework/gerador/README.md`](../../framework/gerador/README.md) |
| A-08 | Todo app e dashboard passa pelo gate do system design G4 (`@g4ai/ds`, sem credencial, fontes só leitura) | Coerência visual e segurança | Sem fonte | [`docs/SYSTEM-DESIGN-G4.md`](../SYSTEM-DESIGN-G4.md) |
| A-09 | Template portátil, sem chave embutida; o harness injeta contexto e credenciais | Rodar em qualquer harness | Acoplar a um harness | [`docs/HARNESS.md`](../HARNESS.md) |
| A-10 | Cópia limpa da origem, sem fork e sem histórico | O histórico original tem dados pessoais e de infraestrutura | Fork | [`ORIGEM.md`](../../ORIGEM.md) |
| A-11 | Convenção no cliente: 1 Galt líder + 1 por departamento | Herdada do método da G4 Factory | Rodada de todos os especialistas | [`galts/README.md`](../../galts/README.md) |
| A-12 | Rotinas: determinístico por padrão; LLM só para linguagem ou julgamento; envio sempre com aprovação | Previsibilidade e custo | Rotina 100% LLM | [`rotinas/README.md`](../../rotinas/README.md) |
| A-13 | Menor solução primeiro: processo → integração → skill → Galt → app/dashboard; o método mora no núcleo | Evitar transformar toda dor em app | Método dentro da Factory | [`framework/metodo/METODO-SKILL-GALT-APP.md`](../../framework/metodo/METODO-SKILL-GALT-APP.md) |
| A-14 | JEV só sugere; travas determinísticas e a pessoa decidem; nenhuma chamada passa de 32 KiB | Calibração: no piloto, a JEV ficou cerca de 20 pontos acima da fórmula determinística | Seguir a JEV direto | `factory/jev/README.md` |
| A-15 (D-01) | Grafia **Galt / Galts**, aplicada em textos, pasta `galts/`, `docs/GALTS.md`, ids `galt-<slug>`, campos `galt_id` e `usa_galts` e scripts | Decisão do Felipe em 08/12/2026 | As grafias antigas | [`DECISOES-EM-ABERTO.md`](../DECISOES-EM-ABERTO.md) |
| A-16 | Pasta de trabalho `rascunho/<cliente>/`, fora do Git, com a mesma estrutura do repositório do cliente | Ter onde gerar e validar antes do checkpoint sem dado de cliente no template | Gerar direto no repositório do cliente | [`framework/checkpoint-repositorio.md`](../../framework/checkpoint-repositorio.md) |
| A-17 | Abertura pergunta o modo **antes** de levantar insumos ou oferecer a Factory | Uma ordem única para todos os documentos | Rodar a Factory primeiro | [`framework/ABERTURA.md`](../../framework/ABERTURA.md) |
| A-18 | Molde copiado e `<preencha>` não contam como cobertura; pasta sem nada para validar é reprovada no gate | Evitar falsa segurança no checkpoint | Contar arquivo presente como coberto | `scripts/cobertura.py`, `scripts/gate_tecnico.py` |

## Em aberto (fonte: [`DECISOES-EM-ABERTO.md`](../DECISOES-EM-ABERTO.md))
| # | Tema | Situação | Quem decide |
|---|---|---|---|
| D-02 | Promover a JEV ao núcleo do Framework | Proposta: só por ADR, se o protótipo validar | Felipe |
| D-03 | Endpoint da JEV (`/v1/decisions` × `/v1/systemone`) | Confirmar antes de implementar o cliente HTTP | Time técnico, com o Felipe |
| D-04 | Opção "Template repository" do GitHub | **Ligada desde 09/12/2026** (resolvida). "Use this template" disponível; a cópia limpa do commit continua como alternativa. Os validadores reconhecem o molde pelo marcador `.g4-molde`, que deve ser removido do repositório do cliente | Felipe |
| D-05 | Metadados de autor no histórico | Pendente; a varredura só avisa; alternativa: squash no merge com autor noreply | Felipe |
| D-06 | Ativar o CI em `.github/workflows/` | Pendente de quem tem permissão de workflow | Felipe |
| D-07 | Catálogo de skills revisado | Pendente; só o modelo existe | Felipe, com o time técnico |

## Registro formal
O template tem [`docs/adr/`](../adr/README.md) (decisão de arquitetura já tomada) e [`docs/rfc/`](../rfc/README.md) (proposta antes da decisão), cada uma com modelo (`ADR-NNNN-<slug>.md`, `RFC-NNNN-<slug>.md`). Nenhum ADR nem RFC está registrado ainda. As decisões do template seguem em `docs/ARQUITETURA.md` e `docs/DECISOES-EM-ABERTO.md`, e D-02 prevê ADR para promover a JEV ao núcleo.
