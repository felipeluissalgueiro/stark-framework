# Roteiro de onboarding guiado

Este é o roteiro que **qualquer agente** (Claude Code, Codex, Cursor, Grok, Gemini, outro harness) segue ao abrir este repositório. O agente é o **guia**: conduz a pessoa do zero até a operação de IA da empresa configurada, **uma pergunta por turno**, com o estado salvo no próprio repositório para retomar depois.

Vale no template e em todo repositório de cliente gerado por ele.

## Como o agente começa (sempre)
1. Rode `python3 scripts/proximo_passo.py` (`--json` para harness que prefere dados). Se o harness não executa comandos, leia `onboarding/estado.json` e este roteiro e aplique as mesmas regras à mão. O script lê o estado (`onboarding/estado.json` da pasta de trabalho) e a cobertura, e diz o **passo atual**, a **pergunta** a fazer, o critério de pronto e o validador.
2. Se a pessoa pediu outra coisa (uma pergunta, uma correção pontual), atenda o pedido e, no fim, ofereça voltar ao roteiro. Não force o roteiro sobre um pedido explícito.
3. Senão, faça **só a pergunta indicada** e espere a resposta. Não despeje o roteiro inteiro, não faça várias perguntas juntas, não gere nada antes da resposta.
4. Depois da resposta: grave o que foi decidido e avance com `python3 scripts/proximo_passo.py --concluir <n> --por "<quem respondeu>" --decisao "<resumo>"`. Rode de novo o script para saber o próximo passo.

## Onde fica o estado
| Contexto | Como reconhecer | Pasta de trabalho | Estado |
|---|---|---|---|
| Template | existe o arquivo `.g4-molde` na raiz | `rascunho/<empresa>/` (fora do Git) | `rascunho/<empresa>/onboarding/estado.json` |
| Repositório do cliente | não existe `.g4-molde` | a raiz do repositório | `onboarding/estado.json` (versionado) |

- Estado novo: `python3 scripts/proximo_passo.py --iniciar <empresa>`, copiando o [modelo](estado.modelo.json). No template, a pasta de trabalho é criada se faltar.
- **Retomada:** se o estado já existe, o agente continua do `passo_atual`, sem refazer perguntas respondidas (as decisões ficam em `decisoes`). Se o repositório já tem áreas preenchidas e não tem estado (repos criados antes deste roteiro), `--iniciar` confere a cobertura e marca como concluídas, por retomada, as áreas que o `cobertura.py` dá como cobertas; o roteiro segue do primeiro passo pendente.
- Se o estado diz que uma área está concluída, mas a cobertura voltou a reprovar, o script reabre aquele passo.
- `<empresa>` é um identificador curto, sem dado pessoal. Segredo nunca entra no estado: só o **nome** de variável.

## Regras do guia
- **Uma pergunta por turno**, em múltipla escolha quando houver opções, com a recomendação marcada e uma alternativa com trade-off.
- Procure o fato nos insumos antes de perguntar. Não repita pergunta já respondida.
- Decisão é da pessoa: o agente não deduz decisão humana. Silêncio ou "depois vejo" não é decisão.
- Cada passo de área fecha com **segue, repensa ou mata**: segue libera só o próximo passo; repensa refaz este; mata descarta o item e registra o motivo.
- No máximo cerca de 6 perguntas por área, sem mínimo e sem cota.
- Fato, relato, hipótese, proposta e decisão separados. O que não tem fonte vira `<lacuna: motivo>`, nunca invenção.
- Segredos (tokens, senhas, chaves) nunca no chat, no repositório ou no log. Se a pessoa colar um segredo, avise, não grave e peça que ela troque a credencial.
- Nada é enviado, publicado, mesclado na branch principal ou implantado sem ordem explícita da pessoa responsável (`empresa/alcadas.md`).
- Grafia: **Galt** e **Galts**.

## Modo completo × guiado
O passo 1 pergunta o modo. **Guiado (lockstep):** cada passo de área (3 a 10) é um ciclo **artefato → pergunta → decisão → registro → segue / repensa / mata**. **Completo:** os passos 3 a 10 são gerados em sequência, sem pausa, e marcados como `gerado`; a pessoa revisa tudo no passo 11. Os validadores e as regras são os mesmos nos dois modos.

## Ordem e por quê
A ordem segue a dependência real dos moldes: cada passo só usa o que os anteriores já fixaram.

**Decisão D-08 (Felipe, 09/12/2026): ordem aprovada como está**, com os Galts no passo 5, depois de empresa e processos. Ver [RFC-0001](../docs/rfc/RFC-0001-onboarding-guiado.md).

| # | Passo | Depende de | Por que nesta posição |
|---|---|---|---|
| 0 | Abertura | — | Sem saber a empresa e o contexto (template ou cliente), não há onde gravar. |
| 1 | Modo | 0 | Muda o ritmo de todo o resto (pausa por área ou não). |
| 2 | Ambiente e insumos | 1 | Tudo que for gerado precisa citar `insumos_origem`; sem fonte, só lacuna. |
| 3 | Empresa | 2 | Perfil, time e alçadas definem os departamentos e quem decide, que os Galts usam. |
| 4 | Processos | 3 | Um Galt existe para um **caso recorrente**, que sai de um processo; sem processo, o Galt seria inventado. |
| 5 | Galts | 3, 4 | O molde do Galt exige caso recorrente, departamento, "responde a" e `insumos_origem`. É o **primeiro passo de construção**. |
| 6 | Skills | 4, 5 | Cada skill tem `galt_id` e `processo_id`. |
| 7 | Rotinas | 5, 6 | Cada rotina exige "Galt responsável" e usa skills. |
| 8 | Fluxos | 4 a 7 | O fluxo liga processos a executores (Galt, skill, rotina, app ou pessoa). |
| 9 | Apps | 4 a 8 | Menor solução primeiro: app só para o que skill, Galt e rotina não resolvem. |
| 10 | Dashboards | 4, 5, 9 | Mede processos e Galts que já existem. |
| 11 | Validação e revisão | 3 a 10 | Gate de todas as áreas e revisão das hipóteses. |
| 12 | Fechamento | 11 | Checkpoint (template) ou PR (repo do cliente) e próximos passos. |

```mermaid
flowchart TD
  P0[0 Abertura] --> P1[1 Modo]
  P1 --> P2[2 Ambiente e insumos]
  P2 --> P3[3 Empresa]
  P3 --> P4[4 Processos]
  P4 --> P5[5 Galts]
  P5 --> P6[6 Skills]
  P6 --> P7[7 Rotinas]
  P7 --> P8[8 Fluxos]
  P8 --> P9[9 Apps]
  P9 --> P10[10 Dashboards]
  P10 --> P11[11 Validação e revisão]
  P11 -- repensa --> P3
  P11 --> P12[12 Fechamento]
```

## Passos
Cada passo tem a pergunta que o agente faz, o que deixa o passo pronto e o validador. O script lê esta seção: mantenha o formato dos campos.

## Passo 0 · Abertura
- **id:** abertura
- **Área:** —
- **O agente faz antes de perguntar:** confere `python3` e `git`; vê se está no template (`.g4-molde`) ou num repositório de cliente; lê `empresa/perfil.md` se existir. Não lê o repositório inteiro.
- **Pergunta (template):** Oi! Eu vou te guiar, passo a passo, na montagem da operação de IA de uma empresa: contexto, processos, Galts (agentes), skills, rotinas, fluxos, apps e dashboards. Uma pergunta por vez, e você pode parar e retomar quando quiser. Para começar: **qual é a empresa?** Me diga o nome; eu uso um identificador curto (ex.: `acme`), sem dado pessoal.
- **Pergunta (repo do cliente):** Oi! Este repositório é da `<empresa>` e eu vou te guiar na configuração da operação de IA dela, uma pergunta por vez. Antes de seguir: **confirma que vamos trabalhar na `<empresa>`?** 1) Sim. 2) Não, é outra empresa (qual?).
- **Pronto quando:** existe `onboarding/estado.json` na pasta de trabalho, com `empresa` preenchida.
- **Validador:** `python3 scripts/proximo_passo.py` aponta o passo 1.

## Passo 1 · Modo
- **id:** modo
- **Área:** —
- **Pergunta:** Como você quer construir a solução da `<empresa>`? 1) **Guiado (recomendado para quem está começando):** eu passo área por área, mostro o que proponho com a evidência e te pergunto uma decisão por vez. 2) **Completo:** eu gero todas as áreas de uma vez a partir dos documentos e você revisa no fim.
- **Pronto quando:** `modo` gravado no estado (`guiado` ou `completo`) com quem decidiu e quando.
- **Validador:** `python3 scripts/proximo_passo.py --concluir 1 --modo <guiado|completo> --por "<nome>"`.

## Passo 2 · Ambiente e insumos
- **id:** insumos
- **Área:** —
- **O agente faz antes de perguntar:** preenche `harness/contexto.yaml` (cópia de `harness/contexto.modelo.yaml`) com o que sabe do próprio harness: nome, capacidades reais e fuso. Só **nomes** de variáveis, nunca valores.
- **Pergunta:** Que material sobre a `<empresa>` você já tem para eu ler? Pode marcar mais de um: 1) gravação ou notas da call de venda; 2) onboarding; 3) reunião de aprofundamento; 4) estudo do Process AI; 5) formulário de processos respondido; 6) nada ainda: prefiro responder suas perguntas aqui (recomendado se não houver documento).
- **Perguntas de apoio:** Onde estão os arquivos (cole aqui, coloque em `insumos/` ou diga qual conector do seu harness eu uso)? | Algum material que eu **não** devo ler?
- **Pronto quando:** `insumos/` tem ao menos um documento ou uma entrevista registrada, com o inventário em `insumos/README.md` (código, tipo, situação, fonte e data de cada insumo); fonte inacessível vira lacuna com motivo. A entrevista (opção 6) fica em `insumos/entrevista-<AAAA-MM-DD>.md`, do tipo `entrevista`, com quem respondeu, data e hora com fuso e quem conduziu (ver "Entrevista guiada" abaixo).
- **Validador:** `python3 scripts/proximo_passo.py --concluir 2 --por "<nome>"`: além de `insumos/` não estar vazio, o inventário precisa citar só tipos válidos, e toda `entrevista` listada como presente precisa do arquivo com quem respondeu e data e hora com fuso.

### Entrevista guiada (quando não há documento)
Tipo de insumo `entrevista` (decisão D-09, Felipe, 09/12/2026). Se a pessoa escolher a opção 6, ou se os documentos cobrirem só parte do necessário, o agente **conduz a entrevista**:
1. Copia [`entrevista.modelo.md`](entrevista.modelo.md) para `insumos/entrevista-<AAAA-MM-DD>.md` e registra no topo: quem respondeu (nome e papel), data e hora com fuso e quem conduziu.
2. Faz **uma pergunta por turno**, na ordem do modelo:
   1. o que a empresa faz e para quem vende;
   2. como o time se divide e quem decide o quê;
   3. quais sistemas e canais usam hoje (só nomes, nunca senha);
   4. quais processos se repetem toda semana e qual dá mais retrabalho;
   5. o que dispara cada processo, as etapas e onde trava;
   6. quem revisa o trabalho e o que não pode ser feito sem aprovação;
   7. o que a pessoa gostaria de acompanhar (números, prazos, pendências).
   Se um documento já responde uma pergunta, pula e cita o documento.
3. Registra cada resposta com a natureza: **relato** (a pessoa disse), **fato** (só com documento ou sistema conferido) ou **hipótese** (inferência do agente, marcada). Não respondido vira `<lacuna: motivo>`.
4. Acrescenta a linha da entrevista no inventário `insumos/README.md`: código (ex.: `E1`), `tipo: entrevista`, situação `presente`, fonte "entrevista guiada com <quem respondeu>" e data.
5. Mostra a consolidação (fatos, relatos, hipóteses e lacunas) e pergunta: **o registro da entrevista está certo?** 1) Sim, segue. 2) Corrigir (o quê?). Só então conclui o passo 2.

Os itens gerados a partir da entrevista citam `insumos_origem: [entrevista]`. Se depois chegar um documento que confirma ou contradiz um relato, some o tipo do documento ou registre a divergência como lacuna.

## Passo 3 · Empresa
- **id:** empresa
- **Área:** empresa
- **Pergunta:** Com base em <insumos>, a `<empresa>` faz <resumo em uma frase>, para <clientes>, com o time organizado em <departamentos>. Está certo? 1) Segue. 2) Repensa (o que corrigir?). Sem insumo, pergunte primeiro: **o que a empresa faz e para quem vende?**
- **Perguntas de apoio:** Como o time se divide (áreas ou departamentos) e quantas pessoas há em cada? | Quem decide o quê (CEO, diretores) e o que precisa de aprovação? | Quais sistemas e canais vocês usam hoje (só nomes, sem senha)? | Como a empresa fala com clientes (tom)? | Qual o maior gargalo hoje?
- **Pronto quando:** `empresa/` (perfil, CEO, time, alçadas, cultura e tom, stack e contas) com conteúdo ou lacuna com motivo; os departamentos listados em `empresa/time.md`.
- **Validador:** `python3 scripts/cobertura.py` com Empresa `[coberta]` e revisão da pessoa.

## Passo 4 · Processos
- **id:** processos
- **Área:** processos
- **Pergunta:** Encontrei estes processos recorrentes: <lista com evidência>. Por qual começamos a detalhar? 1) <recomendado, com motivo>. 2) <alternativa, com trade-off>. Sem insumo, use o formulário de processos (`processos/formulario-modelo.md` no template), uma pergunta por vez.
- **Perguntas de apoio:** O que dispara o processo? | Quais as etapas, na ordem de hoje? | Onde trava ou gera retrabalho? | Quem recebe o resultado?
- **Pronto quando:** cada processo em `processos/` tem Objetivo, Gatilho e diagrama Mermaid, marcado "a validar" até a pessoa confirmar.
- **Validador:** `python3 scripts/validar_mermaid.py processos/` e `python3 scripts/cobertura.py` com Processos `[coberta]`.

## Passo 5 · Galts
- **id:** galts
- **Área:** galts
- **Pergunta:** Proponho este mapa de Galts: um líder e um por departamento, cada um preso a um caso recorrente dos processos: <mapa com evidência>. 1) Segue. 2) Repensa (qual Galt muda?). 3) Mata (qual Galt sai e por quê?).
- **Perguntas de apoio:** Para cada Galt: quem revisa o que ele faz e quando? | O que ele nunca pode fazer sozinho? | Quando ele para e chama uma pessoa?
- **Pronto quando:** cada Galt em `galts/` tem Caso recorrente, Entradas e fontes, Responde a e `insumos_origem`; hipótese marcada como hipótese.
- **Validador:** `python3 scripts/gate_tecnico.py <pasta>` e Galts `[coberta]` na cobertura.

## Passo 6 · Skills
- **id:** skills
- **Área:** skills
- **Pergunta:** Para os Galts aprovados, proponho estas skills (gatilho → passos → saída verificável): <lista>. 1) Segue. 2) Repensa (qual?). 3) Mata (qual?).
- **Pronto quando:** cada skill em `skills/<id>/SKILL.md` tem Quando usar, Passo a passo, Saída verificável, `galt_id` e `processo_id`.
- **Validador:** `python3 scripts/gate_tecnico.py <pasta>` e Skills `[coberta]`.

## Passo 7 · Rotinas
- **id:** rotinas
- **Área:** rotinas
- **Pergunta:** Destas rotinas do pacote genérico, quais fazem sentido para a `<empresa>`? <lista recomendada, com o Galt responsável e o horário>. 1) As recomendadas. 2) Outra combinação (quais?).
- **Perguntas de apoio:** Em que dias e horários a rotina roda? | Cada passo é LLM ou determinístico? | Quem recebe o resultado?
- **Pronto quando:** cada rotina tem Problema escrito, Galt responsável e passos classificados (LLM × determinístico).
- **Validador:** `python3 scripts/gate_tecnico.py <pasta>` e Rotinas `[coberta]`.

## Passo 8 · Fluxos
- **id:** fluxos
- **Área:** fluxos
- **Pergunta:** Este é o caminho do trabalho de ponta a ponta para <processo>, com os handoffs entre Galts, skills e pessoas: <fluxo>. 1) Segue. 2) Repensa (qual etapa?).
- **Pronto quando:** cada fluxo tem Etapas e Handoffs, ligado aos processos.
- **Validador:** `python3 scripts/gate_tecnico.py <pasta>` e Fluxos `[coberta]`.

## Passo 9 · Apps
- **id:** apps
- **Área:** apps
- **Pergunta:** Precisa de um app próprio para <necessidade>, ou skill, Galt e rotina já resolvem? 1) Não precisa agora (recomendado se nada exigir tela ou dado próprio): registro em `apps/NA.md`. 2) Sim: abro a proposta do app (briefing, PRD, RFC e ADR), só como proposta.
- **Pronto quando:** `apps/<id>/` com `01-briefing`, `02-prd`, `03-rfc` e `04-adr-stack` marcados "proposta", **ou** `apps/NA.md` com motivo, evidência e quem decidiu.
- **Validador:** `python3 scripts/gate_tecnico.py apps/<id>` e Apps `[coberta]` ou `[N/A justificado]`.

## Passo 10 · Dashboards
- **id:** dashboards
- **Área:** dashboards
- **Pergunta:** Para acompanhar se está funcionando, proponho medir <métricas>, ligadas a <processos e Galts>. Quais entram primeiro? 1) <recomendadas>. 2) Outra escolha (quais?).
- **Pronto quando:** cada dashboard tem Métricas e Narrativa; número sem fonte vira lacuna.
- **Validador:** `python3 scripts/gate_tecnico.py <pasta>` e Dashboards `[coberta]`.

## Passo 11 · Validação e revisão
- **id:** validacao
- **Área:** —
- **O agente faz antes de perguntar:** roda `cobertura.py`, `gate_tecnico.py`, `validar_mermaid.py`, `checar_links.py` e `varredura.sh --historico`; lista as hipóteses e os itens "a validar" por área (o script conta).
- **Pergunta:** Tudo passou nos validadores, com <n> hipóteses e <n> lacunas abertas. Qual destas hipóteses validamos primeiro? 1) <a de maior impacto>. 2) <outra>. 3) Aceito as hipóteses e lacunas como estão e seguimos para o fechamento.
- **Pronto quando:** cobertura sem `[FALTA]`, gate com código 0, varredura sem segredo, e a pessoa aceitou explicitamente as hipóteses e lacunas que ficam.
- **Validador:** os cinco comandos acima com código 0 (avisos de autor da varredura vão para a pessoa decidir).

## Passo 12 · Fechamento
- **id:** fechamento
- **Área:** —
- **Pergunta (template):** Cobri todas as áreas da `<empresa>`. Resumo: <contagens por área, hipóteses e lacunas>. **Posso criar o repositório da empresa?** 1) Sim, criar agora. 2) Não, quero revisar uma área antes (qual?).
- **Pergunta (repo do cliente):** Configuração da `<empresa>` concluída. Resumo: <contagens por área, hipóteses e lacunas>. **Posso gravar tudo numa branch e abrir um PR para revisão?** 1) Sim. 2) Não, quero revisar uma área antes (qual?).
- **Pronto quando:** no template, o checkpoint de `framework/checkpoint-repositorio.md` foi cumprido com confirmação explícita (quem, data e hora com fuso); no repositório do cliente, PR aberto **sem merge**. O estado fica com `concluido: true` e a lista dos próximos passos (ativar Galts e rotinas no harness, fechar lacunas).
- **Validador:** `python3 scripts/proximo_passo.py` responde "Onboarding concluído".
