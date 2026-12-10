# Checkpoint uniforme: criar o repositório do cliente

Vale **igual nos dois modos** (criação completa e entrega guiada).

## Pasta de trabalho antes de o repositório do cliente existir
Até o checkpoint, **o repositório do cliente não existe**. Tudo é preenchido na **pasta de trabalho** `rascunho/<cliente>/`, dentro deste checkout do template:

```
rascunho/<cliente>/
  onboarding/      estado.json do roteiro guiado (passo atual, modo, decisões com quem e quando)
  insumos/         documentos do cliente (venda, onboarding, aprofundamento, process_ai, formulário de processos) ou a entrevista guiada (entrevista)
  factory-saida/   opcional: cópia do insumos.json da Factory, se ela for usada
  empresa/  processos/  galts/  skills/  rotinas/  fluxos/  apps/  dashboards/
```

- A pasta tem a **mesma estrutura do repo do cliente**: o que está nela é o que vai para o repositório quando ele for criado.
- `rascunho/` é **ignorada pelo Git** (`.gitignore`; só o `README.md` dela é versionado). Dado de cliente nunca entra em commit do template.
- `<cliente>` é um identificador (slug) sem dado pessoal. Segredos nunca entram na pasta: só o **nome** das variáveis.
- Os validadores rodam sobre ela: `python3 scripts/cobertura.py rascunho/<cliente>` e `python3 scripts/gate_tecnico.py rascunho/<cliente>`.
- O agente cria a pasta na [abertura](ABERTURA.md), antes de gerar qualquer área, e a usa nos dois modos.

## Quando
Depois de passar por todas as áreas de [`COBERTURA.md`](COBERTURA.md) e de `python3 scripts/cobertura.py rascunho/<cliente>` e `python3 scripts/gate_tecnico.py rascunho/<cliente>` passarem. Molde copiado e campo `<preencha>` **não contam** como cobertos: preencha, marque `<lacuna: ...>`, apague o que não se aplica ou justifique em `NA.md`.

## O que o agente diz (texto-modelo)
> Cobri todas as áreas de `<cliente>`: empresa, processos, Galts, skills, rotinas, fluxos, apps e dashboards.
> Resumo: <n> processos, <n> Galts, <n> skills, <n> rotinas, <n> fluxos, <n> apps, <n> dashboards; <n> hipóteses e <n> lacunas abertas.
> Gate técnico: <passou | itens pendentes>.
> **Posso criar o repositório do cliente?**
> 1. Sim, criar agora.
> 2. Não, quero revisar uma área antes (qual?).

## Regras
- **Só cria com confirmação explícita** do usuário ("sim", "pode criar", opção 1). Silêncio, "ok, depois vejo" ou resposta ambígua **não** é confirmação.
- No modo completo, o mesmo checkpoint se aplica antes de criar: gerar tudo de uma vez não autoriza criar o repositório.
- A confirmação registra: quem confirmou, data e hora com fuso, e o resumo apresentado (checkpoint de decisão em [`docs/SESSAO.md`](../docs/SESSAO.md)).
- O repositório do cliente é **privado**, criado a partir deste template, **sem fork** e sem histórico de outro cliente. Registrar em `ORIGEM.md` o commit do template usado.
- Depois da confirmação, o conteúdo de `rascunho/<cliente>/` é levado para o repositório novo (mesma estrutura) e a pasta de trabalho deixa de ser a fonte.
- **O repositório do cliente também guia quem o abre.** Junto com o conteúdo, entram da exportação limpa do template: `onboarding/ROTEIRO.md`, `onboarding/README.md`, `onboarding/estado.modelo.json`, `scripts/proximo_passo.py` (com os demais `scripts/`), `CLAUDE.md`, `GEMINI.md` e `.github/copilot-instructions.md`. O `AGENTS.md` do cliente mantém o item 0 de "Ao iniciar" (rodar `python3 scripts/proximo_passo.py` e seguir o roteiro) e o `README.md` do cliente abre com o bloco "Agente: comece aqui" do README do template. O `onboarding/estado.json` da pasta de trabalho vai junto, para o roteiro retomar no passo 12 (fechamento) dentro do repo novo.
- **"Template repository" (D-04, resolvida em 09/12/2026):** a opção está **ligada**. O repositório do cliente pode ser criado pelo botão **"Use this template"** do GitHub, que gera um repositório novo sem histórico de commits do template. Depois, remova `.g4-molde` do repo novo e registre o commit do template em `ORIGEM.md`. A alternativa continua sendo a cópia limpa do commit do template (sem fork e sem histórico). Ver [`docs/DECISOES-EM-ABERTO.md`](../docs/DECISOES-EM-ABERTO.md).
- **Marcador `.g4-molde`:** o template tem o arquivo `.g4-molde` na raiz. É ele que faz `scripts/cobertura.py` e `scripts/gate_tecnico.py` tratarem o repositório como molde (ter a pasta `templates/` não basta). Ao criar o repositório do cliente por cópia do template, **remova `.g4-molde`** do repo novo; assim o repo do cliente é tratado como cliente (README.md, catalogo.md e exemplos/ do cliente com `<preencha>` reprovam) e `ORIGEM.md` registra o commit do template.
- Criar o repositório não autoriza: convidar pessoas, mudar permissões, publicar, fazer merge na branch principal, deploy ou enviar algo ao cliente. Cada um desses segue `empresa/alcadas.md`.
- Gate técnico não é aprovação de publicação.

## Se o usuário pedir revisão
Volta à área indicada, no ciclo do modo guiado (artefato → grill → decisão → registro), e retorna a este checkpoint.
