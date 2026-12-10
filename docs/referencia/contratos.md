# Contratos

Interfaces entre componentes. Cada contrato tem a fonte de verdade indicada; esta página resume e não substitui o arquivo de origem.

## 1. Insumos e saída da Factory (`factory.insumos.v1`)
- **Fonte de verdade do núcleo:** [`framework/INSUMOS.md`](../../framework/INSUMOS.md). **Da Factory (opcional):** `factory/CONTRATO-SAIDA.md` e `factory/schemas/insumos.schema.json` (citados como texto, por regra do núcleo).
- **Duas fontes, mesma regra:** documentos do cliente em `rascunho/<cliente>/insumos/` (padrão) ou cópia da saída da Factory em `rascunho/<cliente>/factory-saida/insumos.json` (opcional). Todo item gerado cita `insumos_origem` (≥ 1 tipo, só de documentos que existem) e `evidencia`. Sem fonte: lacuna ou hipótese marcada.
- **Tipos de insumo:** `venda`, `onboarding`, `aprofundamento`, `process_ai`, `formulario_processos`, `entrevista` (D-09, 09/12/2026).
- **Campos de `factory.insumos.v1`:**
  | Campo | Regra |
  |---|---|
  | `versao` | `"factory.insumos.v1"` |
  | `cliente` | Identificador do cliente; no template, sempre `<cliente>` |
  | `insumos[]` | `tipo`, `situacao` (`presente`, `ausente`, `sem_acesso`), `fonte` (descrição, sem link com credencial), `data` |
  | `empresa.sistemas_cliente[]` | Sistemas que o cliente já usa e que os insumos citam |
  | `dores[]` | `id`, `descricao`, `area`, `insumos_origem[]`, `evidencia`, `hipotese`, `impacto` opcional |
  | `processos[]` | `id`, `nome`, `area`, `descricao`, `etapas[]`, `gatilho`, `fim`, `dores[]`, `sistemas[]`, `insumos_origem[]`, `evidencia`, `cobertura`, `lacunas[]` |
  | `jev` | `situacao` (`usada`, `indisponivel`, `nao_aplicavel`), `respostas[]` com `id`, `valor`, `confianca`, `trava_aplicada`, `cobertura` |
  | `lacunas[]` | O que precisa ser confirmado com o cliente |
- **Invariantes conferidas por `factory/scripts/validar_insumos.py`:**
  1. Todo item de `dores` e `processos` tem `insumos_origem` não vazio, só com tipos `presente`.
  2. Todo item tem `evidencia` não vazia.
  3. `processos[].sistemas` está contido em `empresa.sistemas_cliente`.
  4. `processos[].dores` só referencia ids existentes.
  5. Ids no padrão `^[a-z0-9][a-z0-9-]{0,59}$`, sem repetição.
  6. Insumo `ausente` ou `sem_acesso` gera ao menos uma lacuna.
  7. Resposta da JEV com confiança abaixo de 0,6 não pode ter trava nula.
- **Falha:** o validador sai com código 1 e lista os problemas; o LLM do Framework não deve gerar sobre insumos reprovados.
- **Isolamento:** nenhum arquivo fora de `factory/` aponta para ela por link e nenhum validador do núcleo depende dela (teste `NucleoSemFactory`).

## 2. Harness
- **Fonte de verdade:** [`docs/HARNESS.md`](../HARNESS.md) e [`harness/contexto.modelo.yaml`](../../harness/contexto.modelo.yaml).
- **O harness injeta:** contexto do cliente (arquivos), credenciais (variáveis de ambiente ou cofre), ferramentas (conectores) e a identidade de quem confirma.
- **Variáveis citadas (só nomes):** `JEV_API_KEY` (opcional), `LLM_API_KEY` (se o harness não fornecer o LLM). No G4 OS, a chave de cada pessoa vem da plataforma.
- **Regras:** nenhum segredo em repositório, log, issue ou mensagem; script sem a variável para com mensagem clara ou registra lacuna, sem valor padrão; capacidade ausente vira lacuna declarada.

## 3. Sessão, checkpoint, handoff e fechamento
- **Fonte de verdade:** [`docs/SESSAO.md`](../SESSAO.md).
- **`work_id`:** `<cliente-ou-area>-<assunto>-<AAAA-MM-DD>`, minúsculas, sem acento, com hífens; reutilizar quando o resultado esperado é o mesmo; proibido usar id de conversa, hash ou prefixo de teste.
- **Checkpoint:** só em marco, decisão humana, handoff e fechamento. Conteúdo mínimo: objetivo, responsável, aceite, estágio, evidências, decisões (quem e quando, com fuso), modo da abertura e próximos passos.
- **Timeout após escrita ou envio:** resultado desconhecido; reler o destino antes de repetir.
- **Handoff:** de quem, para quem, entrega, evidência, pendências e próximo passo; o novo dono aceita explicitamente; o mesmo `work_id` acompanha.
- **Fechamento:** commit só do escopo; push e merge na branch principal somente com autorização (`empresa/alcadas.md`); checkpoint final com uma releitura; um registro consolidado; sessão encerrada.

## 4. Comunicação
- **Fonte de verdade:** [`docs/SESSAO.md`](../SESSAO.md#comunicação-resumo-do-contrato).
- "Preparar mensagem" gera rascunho; "enviar" só com ordem explícita dentro do escopo. Confirmar envio por releitura. Sem ferramenta ou permissão: entregar rascunho e destino, dizendo que não houve envio.

## 5. Cobertura
- **Fonte de verdade:** [`framework/COBERTURA.md`](../../framework/COBERTURA.md); conferência por `scripts/cobertura.py`.
- **Áreas:** 0 empresa, 1 processos, 2 Galts, 3 skills, 4 rotinas, 5 fluxos, 6 apps, 7 dashboards, conferidas em `rascunho/<cliente>/`.
- **Coberta:** ao menos um item válido e nenhum pendente, **ou** `<pasta>/NA.md` com motivo, evidência e quem decidiu (sem `<preencha`).
- **Item válido:** arquivo `.md` da área que não é cópia idêntica de um molde do template, não contém `<preencha`, tem a **estrutura mínima** da área e tem **conteúdo** de verdade (ao menos 3 campos, células ou parágrafos com conteúdo). Uma linha solta por área, ou `<preencha>` trocado por "x", **não** conta.

| Área | Estrutura mínima |
|---|---|
| Empresa | ao menos 3 campos ou parágrafos preenchidos (`empresa/perfil.md` e demais) |
| Processos | Objetivo, Gatilho e um diagrama Mermaid |
| Galts | Caso recorrente, Entradas e fontes, Responde a, `insumos_origem` |
| Skills | Quando usar (gatilho), Passo a passo, Saída verificável |
| Rotinas | Problema escrito, Galt responsável, 3. Passos classificados |
| Fluxos | Etapas, Handoffs |
| Apps | pasta `apps/<id>/` com `01-briefing`, `02-prd`, `03-rfc` e `04-adr-stack` |
| Dashboards | Métricas, Narrativa |

- **Lacuna explícita conta como tratada, só com motivo:** a lacuna só conta quando diz o motivo ou a fonte que falta, ou quando diz "preencher após <evento>". Exemplos que contam: "`<lacuna: sem fonte>`", "`<lacuna: acesso da equipe não confirmado>`", "**Lacuna:** nenhuma fonte registra o tom da empresa", "Preencher após a visita: ...". `(lacuna)` só conta se o trecho em volta diz o que falta (ex.: "Conteúdo não lido por este repositório (lacuna)").
- **Marcadores soltos não contam:** `<lacuna>`, `<lacuna: …>` e `(lacuna)` sem motivo não são lacuna nem conteúdo. Um molde com `<preencha>` trocado por `<lacuna>` continua pendente. O motivo precisa de texto de verdade (no mínimo 2 palavras e 6 caracteres); "x", "a definir", "tbd" e "pendente" não valem como motivo.
- **Fachada não é conteúdo:** valores como "x", "—" e as fachadas abaixo deixam o campo pendente: `x`, `xx`, `xxx`, `xxxx`, `ok`, `todo`, `tbd`, `tba`, `na`, `n a`, `n d`, `definir`, `preencher`, `a preencher`, `preencher aqui`, `a definir`, `a confirmar`, `a levantar`, `pendente`, `lorem ipsum`, `lorem`, `ipsum`, `sim não`, `sim ou não`, `s n`, `yes no`, `placeholder`, `inserir aqui`, `escreva aqui`, `sem informação` (lista `PLACEHOLDER_CURTO` de `scripts/cobertura.py`), além de valores que só têm pontuação ou travessão.
- **Contagem de lacunas por área:** a cobertura imprime, em cada área, `lacunas: <n> de <m> campo(s)` e lista com `aviso:` os arquivos que registram lacuna válida. Campo = valor de um campo `- **Campo:**`, célula de dados de tabela ou parágrafo.
  | Saída | Quando | Bloqueia? |
  |---|---|---|
  | `[coberta]` | área com item válido, sem pendente e com até 50% dos campos em lacuna | não |
  | `[COBERTA COM LACUNAS]` | mais de 50% dos campos da área são lacuna válida | não (código 0), mas o resumo avisa e troca "Todas as áreas cobertas" por "Áreas tratadas, com lacunas. Pode seguir para o checkpoint só com confirmação explícita do usuário." |
  | `[FALTA]` | área sem item válido, com pendente ou sem `NA.md` válido | sim |
  | `[N/A justificado]` | `NA.md` com motivo, evidência e quem decidiu | não |
- **Integração com o gate:** nas áreas Galts, skills, rotinas, fluxos, apps e dashboards, a cobertura também roda `scripts/gate_tecnico.py` na pasta de trabalho e reprova a área se o gate apontar problema nela.
- **Modo molde × cliente:** o script detecta se está no template pelo marcador **`.g4-molde`** na raiz; a pasta `templates/` sozinha não define molde. O repositório do cliente **não** deve ter `.g4-molde`: ao criar o repositório do cliente, remova o marcador (ver [`framework/checkpoint-repositorio.md`](../../framework/checkpoint-repositorio.md) e D-04).
  | Onde | Comando |
  |---|---|
  | No template | `python3 scripts/cobertura.py rascunho/<cliente>` |
  | No repo do cliente, com o template ao lado | `python3 scripts/cobertura.py --molde ../g4-framework-template .` |
  | No repo do cliente, sem o template | `python3 scripts/cobertura.py --cliente .` (ou nada, se o repo não tem `.g4-molde`; a comparação com o molde fica desligada e o script avisa; `<preencha`, estrutura mínima, conteúdo e lacuna explícita continuam) |
- Aplicado ao próprio template, todas as áreas dão FALTA (esperado).

## 6. Checkpoint de criação do repositório do cliente
- **Fonte de verdade:** [`framework/checkpoint-repositorio.md`](../../framework/checkpoint-repositorio.md).
- **Pré-condição:** todas as áreas cobertas e `python3 scripts/cobertura.py rascunho/<cliente>` e `python3 scripts/gate_tecnico.py rascunho/<cliente>` passando.
- **Confirmação válida:** explícita ("sim", "pode criar", opção 1). Registra quem confirmou, data e hora com fuso e o resumo apresentado.
- **Repositório criado:** privado, a partir do template, sem fork e sem histórico de outro cliente, com o commit do template no `ORIGEM.md` da instância; recebe o conteúdo de `rascunho/<cliente>/`, que deixa de ser a fonte.
- **D-04 (resolvida em 09/12/2026):** a opção "template" do GitHub está ligada; a criação pode ser pelo botão "Use this template" ou por cópia limpa do commit do template. Ao criar o repositório do cliente, remover o marcador `.g4-molde` do repo novo, para que os validadores o tratem como cliente.
- **Não autoriza:** convite de pessoas, mudança de permissões, publicação, merge na principal, deploy ou envio.

## 7. Gate técnico (system design G4)
- **Fonte de verdade:** [`docs/SYSTEM-DESIGN-G4.md`](../SYSTEM-DESIGN-G4.md); conferência por `scripts/gate_tecnico.py` e revisão humana pelo Galt Arquiteto com [`QUALITY-GATES.md`](../QUALITY-GATES.md).
- **Regras obrigatórias:** design system `@g4ai/ds`; sem credencial no código, em `.env` ou em variável `VITE_`; fontes do G4 OS só leitura por `callSourceTool(name, args)` de `src/lib/g4.ts`; fonte indisponível é estado, não zero; documentos com "Fatos e fontes", "Hipóteses" e "Lacunas"; menor solução; dados de exemplo identificados.
- **Gate técnico não é aprovação** de publicação, merge ou deploy.

## 8. Modelo de Galt
- **Fonte de verdade:** [`galts/_modelo.md`](../../galts/_modelo.md) e [`docs/GALTS.md`](../GALTS.md).
- **Id:** `galt-<slug>`; campos de ligação `galt_id` e `usa_galts`.
- **Campos conferidos pelo gate:** Caso recorrente, Acionamento, Entradas e fontes, Resultado, Papel no cliente, Responde a, Revisão humana, Parada / escalonamento, Limites, `insumos_origem` e `hipotese`. No repositório do cliente, nenhum campo pode ficar com `<preencha>` (moldes e exemplos são ignorados nessa checagem).
- **Estrutura mínima na cobertura:** Caso recorrente, Entradas e fontes, Responde a e `insumos_origem`.

## 9. Rotina
- **Fonte de verdade:** [`rotinas/construcao/TEMPLATE-ROTINA.md`](../../rotinas/construcao/TEMPLATE-ROTINA.md).
- **Obrigatório:** problema escrito (HOJE... TEM QUE... QUANDO...), Galt responsável, dono humano e revisor, gatilho com fuso e dias úteis, passos classificados em LLM, determinístico ou híbrido, efeitos externos com aprovação, fluxograma, critério de pronto, parada e medida, ligações com as seis categorias e "Fatos e fontes", "Hipóteses" e "Lacunas".
- **Conferido por** `gate_tecnico.py` nas rotinas da pasta do cliente.

## 10. Alçadas
- **Fonte de verdade:** [`empresa/alcadas.md`](../../empresa/alcadas.md).
- **Efeitos com dono obrigatório:** enviar mensagem a terceiro, publicar, criar o repositório do cliente, merge ou deploy, conceder acesso ou compartilhar, gasto.
- **Sem dono preenchido:** o efeito não acontece; vira rascunho e lacuna.

## 11. Pull request do template
- **Fonte de verdade:** [`.github/PULL_REQUEST_TEMPLATE.md`](../../.github/PULL_REQUEST_TEMPLATE.md).
- **Checklist:** varredura com histórico sem achados; verificações do CI verdes (no CI ou localmente); nenhum dado de cliente; nenhum segredo, e-mail, telefone ou id de conta/grupo; sem merge ou deploy sem ordem humana; gate técnico não é aprovação.
