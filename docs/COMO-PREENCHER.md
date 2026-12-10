# Como preencher depois das reuniões

0. **O agente conduz:** ao abrir o repositório, ele roda `python3 scripts/proximo_passo.py` e segue `onboarding/ROTEIRO.md`, uma pergunta por turno, com o estado salvo em `onboarding/estado.json`. Os itens abaixo são o que o roteiro percorre.
1. **Siga `framework/ABERTURA.md`**: primeiro o modo (criação completa ou entrega guiada); depois os insumos (documentos do cliente em `rascunho/<cliente>/insumos/`; a Factory, se existir, é fonte opcional: `framework/INSUMOS.md`). Tudo é preenchido na **pasta de trabalho `rascunho/<cliente>/`**, que não vai para o Git. O repo do cliente (privado, separado, criado a partir deste template, sem fork) só nasce no checkpoint de `framework/checkpoint-repositorio.md`, com confirmação explícita. Nunca preencha dados de cliente nos arquivos do template.
2. **Reunião de descoberta → `rascunho/<cliente>/empresa/perfil.md`** (o que a empresa faz, para quem, canais, ferramentas).
3. **CEO → `rascunho/<cliente>/empresa/ceo.md`**: o CEO entra como multiplicador: o que decide, o que delega, o que quer ver, como prefere ser acionado.
4. **Time → `rascunho/<cliente>/empresa/time.md` e `rascunho/<cliente>/empresa/pessoas/`**: uma ficha por pessoa, só papel, rotina, ferramentas e dores. Contatos ficam em sistema próprio, não no repo.
5. **Process AI → `rascunho/<cliente>/empresa/process-ai/`**: importe estudo, dores e processos; registre a fonte de cada item em `fontes.md`.
6. **Galts** (em `rascunho/<cliente>/galts/`): copie `galts/_modelo.md`, personalize os Galts úteis (ex.: secretária de mensageria) e descarte o resto.
7. **Rotinas** (em `rascunho/<cliente>/rotinas/`): escolha em `rotinas/pacote-generico/`, use `rotinas/construcao/TEMPLATE-ROTINA.md` e classifique LLM × determinístico.
8. **Rode `python3 scripts/cobertura.py rascunho/<cliente>` e `python3 scripts/gate_tecnico.py rascunho/<cliente>`**, registre `ORIGEM.md` da instância com o commit do template usado e rode `scripts/varredura.sh --historico`.

Campos em branco aparecem como `<preencha: ...>`. Item sem fonte vira **lacuna** explícita, nunca invenção.
