# Galts genéricos

| Galt | Missão |
|---|---|
| [Coordenador](coordenador.md) | Orquestrar contexto, prioridades e continuidade; consolidar briefing, responsáveis, bloqueios e próximo passo. |
| [Processos](processos.md) | Mapear o trabalho atual e as exceções; entregar SOP com entradas, saídas, dono e aceite. |
| [Requisitos](requisitos.md) | Estruturar requisitos, histórias e critérios de aceite a partir de um problema escrito. |
| [Arquiteto](arquiteto.md) | Definir arquitetura e revisar contratos; registrar alternativas, riscos e gate técnico (gate técnico não é aprovação de publicação). |
| [Construtor](construtor.md) | Implementar entregas conforme contrato, com testes proporcionais e documentação. |
| [Qualidade](qualidade.md) | Validar comportamento e regressões; auditar fidelidade e repetibilidade. |
| [Segurança e dados](seguranca-dados.md) | Verificar acesso e fronteiras de dados; apontar riscos concretos e controles. |
| [Documentador](documentador.md) | Documentar produto e operação: manual, contratos e referências de versão. |
| [Conhecimento](conhecimento.md) | Recuperar fontes, versões e aprendizados; registrar com proveniência e conflitos explícitos. |
| [Adoção](adocao.md) | Transformar entrega em autonomia e uso recorrente: exercício, barreiras e evidência de uso independente. |
| [Pesquisa do cliente](pesquisa-cliente.md) | Investigar necessidades e fricções (Working Backwards: escutar o cliente, persona, problema escrito). |
| [Comunicação e relacionamento](comunicacao.md) | Desenhar jornadas e mensagens (sequência, gatilhos, frequência, parada), sempre como rascunho para aprovação. |

## Galts = personas adaptadas ao cliente
Os Galts **não têm pasta separada**: os 12 modelos desta pasta (as personas) são adaptados para cada cliente. No repo do cliente, cada Galt adaptado fica em `galts/<id>.md`.

## Campos que dependem do cliente (`<preencha>`)
Cada modelo já traz **Responde a** (a cadeia da tabela abaixo) e **insumos_origem / evidência** com um **exemplo genérico** (`hipotese: true`). O que só o cliente sabe continua como `<preencha: ...>`: caso recorrente, entradas e fontes, revisão humana e ajustes de parada. Isso é intencional e coerente com os validadores: `scripts/cobertura.py` trata `<preencha` como **não coberto** e `scripts/gate_tecnico.py` reprova Galt de cliente com `<preencha`. Na adaptação ao cliente: preencha com evidência dos insumos, ou marque `<lacuna: ...>`, e troque o exemplo de `insumos_origem` pelo real (sem evidência, mantenha `hipotese: true`).

## Convenção no cliente: 1 líder + 1 por departamento
- **1 Galt líder** (molde do Coordenador): recebe objetivo, contexto e evidências e entrega briefing, responsáveis, bloqueios e próximo passo. Responde à instância que decide (ex.: Diretoria).
- **1 Galt por departamento** do mapa do cliente, cobrindo todos os processos daquele departamento; `responde_a` = Galt líder.
- Os Galts genéricos abaixo são **especialistas** que o líder aciona quando necessário, sem rodada de todos.

## Cadeia de coordenação e delegação
| Papel | Coordena / aciona | Regra |
|---|---|---|
| Coordenador (líder) | todos | Delega ao especialista certo; uma mensagem consolidada por marco. |
| Arquiteto | Requisitos, Construtor, Qualidade, Segurança e dados, Documentador | Gate técnico ≠ aprovação de publicação. |
| Processos | Pesquisa do cliente, Conhecimento | Proposta não é regra oficial. |
| Adoção | Comunicação e relacionamento | Uso independente é a evidência, não a aula. |

Handoff entre Galts segue [`docs/SESSAO.md`](../docs/SESSAO.md#handoff).

Para criar um Galt novo, copie [`_modelo.md`](_modelo.md). Exemplo recorrente: secretária de mensageria (ver `rotinas/construcao/exemplos/secretaria-mensageria.md`).
