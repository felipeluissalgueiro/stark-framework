# Cobertura: áreas que precisam ser cobertas

O agente só chega ao [checkpoint do repositório](checkpoint-repositorio.md) quando **todas** as áreas abaixo estão cobertas. Coberta = tem pelo menos um item gerado e validado, e nenhum item pendente, **ou** uma justificativa registrada de por que não se aplica ao cliente (N/A justificado). Nenhuma área some por esquecimento.

**Molde e `<preencha>` não contam como cobertos.** `scripts/cobertura.py` trata como pendente (e bloqueia a área) todo arquivo que ainda é cópia idêntica de um molde do template ou que ainda contém `<preencha`. O que falta saber vira `<lacuna: ...>`; o que não se aplica é apagado ou vai para `NA.md`. Aplicado ao próprio template, o resultado é "FALTA" em todas as áreas: é o esperado, porque o template só tem molde.

**Estrutura mínima e conteúdo.** Além disso, cada item precisa ter a estrutura mínima da área e conteúdo de verdade. Uma linha solta por área, ou `<preencha>` trocado por "x", **não** conta:

| Área | Estrutura mínima |
|---|---|
| Empresa | ao menos 3 campos ou parágrafos preenchidos (`empresa/perfil.md` e demais) |
| Processos | Objetivo, Gatilho e um diagrama ```mermaid |
| Galts | Caso recorrente, Entradas e fontes, Responde a, `insumos_origem` |
| Skills | Quando usar (gatilho), Passo a passo, Saída verificável |
| Rotinas | Problema escrito, Galt responsável, 3. Passos classificados |
| Fluxos | Etapas, Handoffs |
| Apps | pasta `apps/<id>/` com `01-briefing`, `02-prd`, `03-rfc` e `04-adr-stack` |
| Dashboards | Métricas, Narrativa |

Nas áreas que o gate técnico valida (Galts, skills, rotinas, fluxos, apps, dashboards), a cobertura também roda `scripts/gate_tecnico.py` na pasta de trabalho e reprova a área se o gate apontar problema nela (modelos e exemplos não contam).

**Lacuna explícita conta como tratada, só com motivo.** A lacuna só conta quando diz o motivo ou a fonte que falta, ou quando diz "preencher após <evento>":
- `<lacuna: sem fonte>`, `<lacuna: acesso da Carolina não confirmado>`, `**Lacuna:** nenhuma fonte registra o tom da empresa`, "Preencher após a visita: ...";
- `(lacuna)` só se o trecho em volta diz o que falta (ex.: "Conteúdo não lido por este repositório (lacuna)").

`<lacuna>`, `<lacuna: …>` e `(lacuna)` **soltos, sem motivo, não contam**: não são lacuna nem conteúdo. Um molde com `<preencha>` trocado por `<lacuna>` continua pendente.

**Contagem de lacunas e "COBERTA COM LACUNAS".** `scripts/cobertura.py` imprime, em cada área, `lacunas: <n> de <m> campo(s)` e lista com `aviso:` os arquivos que registram lacuna válida. Campo = valor de um campo `- **Campo:**`, célula de dados de tabela ou parágrafo. Se **mais de 50%** dos campos de uma área forem lacuna válida, a área sai como `[COBERTA COM LACUNAS]`, com aviso no resumo. Isso não bloqueia (código de saída 0), mas nesse caso a frase "Todas as áreas cobertas" **não** aparece: o resumo diz "Áreas tratadas, com lacunas".

**Modo molde × cliente.** `scripts/cobertura.py` decide sozinho se o repositório onde está é o molde pelo marcador **`.g4-molde`** na raiz (arquivo do template). A pasta `templates/` sozinha não define molde. O repo do cliente não deve ter `.g4-molde`: ao criar o repo do cliente, remova o marcador (ver [`framework/checkpoint-repositorio.md`](checkpoint-repositorio.md) e D-04).
- No template: `python3 scripts/cobertura.py rascunho/<cliente>`.
- No repo do cliente, com o template ao lado: `python3 scripts/cobertura.py --molde ../g4-framework-template .`
- No repo do cliente, sem o template: `python3 scripts/cobertura.py --cliente .` (ou nada: a detecção vê que não há `.g4-molde`). A comparação com o molde fica desligada e o script avisa; as outras regras (`<preencha`, estrutura mínima, conteúdo, lacuna explícita) continuam.

**Fachada não é conteúdo.** Além de "x" e "—", valores como "a definir", "tbd", "todo", "pendente", "sim/não", "lorem ipsum" e "a confirmar" são fachada e deixam o campo pendente.

**Moldes no gate.** `scripts/gate_tecnico.py` sempre ignora `_modelo*`, `TEMPLATE-*`, `*-modelo.md` e `NA.md`. `README.md`, `catalogo.md` e `exemplos/` só são ignorados quando a pasta validada é o molde (tem `.g4-molde`); no repo do cliente, esses arquivos com `<preencha>` reprovam. A pasta `exemplos/` é reconhecida pelo caminho relativo à pasta validada.

| # | Área | Pasta no repo do cliente | Validação |
|---|---|---|---|
| 0 | Empresa (personalidade e alçadas) | `empresa/` | revisão humana |
| 1 | Processos do cliente (Mermaid) | `processos/` | `scripts/validar_mermaid.py` |
| 2 | Galts (personas adaptadas) | `galts/` | `scripts/gate_tecnico.py` |
| 3 | Skills | `skills/` | `scripts/gate_tecnico.py` |
| 4 | Rotinas | `rotinas/` | `scripts/gate_tecnico.py` |
| 5 | Fluxos de trabalho | `fluxos/` | `scripts/gate_tecnico.py` |
| 6 | Apps | `apps/` | `scripts/gate_tecnico.py` |
| 7 | Dashboards | `dashboards/` | `scripts/gate_tecnico.py` |

N/A justificado: arquivo `<pasta>/NA.md` com o **motivo**, a **evidência** e quem **decidiu** (o `cobertura.py` confere as três palavras e a ausência de `<preencha`).

Conferência determinística, sobre a [pasta de trabalho](checkpoint-repositorio.md#pasta-de-trabalho-antes-de-o-repositório-do-cliente-existir) `rascunho/<cliente>/`:
- `python3 scripts/cobertura.py rascunho/<cliente>`: todas as áreas cobertas (regras acima).
- `python3 scripts/gate_tecnico.py rascunho/<cliente>`: estrutura de apps, skills, dashboards, fluxos, Galts e rotinas. Para um app só: `python3 scripts/gate_tecnico.py apps/<id>` (ou `--app <pasta>`).
- O gate **valida `rotinas/`**: seções do padrão (Identidade, Gatilho, Passos classificados, Envio e efeitos externos, Fluxograma, Critérios de pronto, Ligações com as seis categorias, Fatos e fontes, Hipóteses, Lacunas) e os campos "Problema escrito" e "Galt responsável".
- O gate não dá OK por omissão: pasta sem nada para validar é reprovada.
- Testes dos próprios validadores: `python3 scripts/testes/test_validadores.py`.
