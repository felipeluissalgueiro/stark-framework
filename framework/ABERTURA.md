# Abertura do G4 Framework Template

Ao iniciar uma sessão de construção para um cliente, o agente **não começa a gerar**. Quem conduz a sessão, passo a passo e com estado salvo, é o [roteiro de onboarding](../onboarding/ROTEIRO.md) (`python3 scripts/proximo_passo.py`); os passos 0 e 1 dele aplicam esta abertura. Primeiro:

1. Confirma o cliente (identificador, sem dado pessoal) e cria a **pasta de trabalho** `rascunho/<cliente>/` (ver [`checkpoint-repositorio.md`](checkpoint-repositorio.md#pasta-de-trabalho-antes-de-o-repositório-do-cliente-existir)), onde tudo é preenchido até o repositório do cliente existir.
2. **Pergunta o modo primeiro**, antes de qualquer outra coisa (inclusive antes de usar a Factory), **uma pergunta só**, em múltipla escolha:

> Como você quer construir a solução de `<cliente>`?
> 1. **Criação completa:** eu gero todas as áreas de uma vez, a partir dos insumos e dos templates, e você revisa no fim.
> 2. **Entrega guiada (lockstep):** eu passo área por área, mostro o que proponho com a evidência e te pergunto uma decisão por vez antes de seguir.

3. Registra a escolha no estado da sessão (ver [`docs/SESSAO.md`](../docs/SESSAO.md)) e no estado do onboarding (`onboarding/estado.json` da pasta de trabalho, com `python3 scripts/proximo_passo.py --concluir 1 --modo <guiado|completo> --por "<nome>"`).
4. **Só depois do modo**, levanta os insumos (ver [`INSUMOS.md`](INSUMOS.md)): os documentos que o usuário trouxer, em `rascunho/<cliente>/insumos/`. A Factory (`factory/`) é **opcional**: se a pasta existir neste checkout, o agente oferece usá-la como fonte adicional de insumos com evidência; se não existir ou o usuário recusar, segue só com os documentos. Sem nenhum insumo, registra a lacuna e pergunta; não gera sem fonte.

## Ordem das áreas (igual nos dois modos)
Ver [`COBERTURA.md`](COBERTURA.md): empresa → processos → Galts → skills → rotinas → fluxos → apps → dashboards.

## Modo 1: criação completa
- Gera todas as áreas em sequência em `rascunho/<cliente>/`, usando [`gerador/`](gerador/README.md), sem pausar entre elas.
- Aplica as mesmas regras anti-AI-slop e os mesmos validadores do modo guiado.
- No fim, apresenta um resumo por área (o que gerou, evidência, hipóteses e lacunas) e segue para o [checkpoint do repositório](checkpoint-repositorio.md).

## Modo 2: entrega guiada em lockstep (método do Dev Workflow)
Para **cada área** da cobertura, o ciclo é:

**artefato → grill → uma decisão → registro → segue / repensa / mata**

1. **Artefato:** mostra a proposta da área (ex.: o mapa de Galts), com `insumos_origem`, evidência, hipóteses e lacunas.
2. **Grill:** desafia a proposta com o usuário. Uma pergunta por turno; recomendação + uma alternativa com trade-off. Busca o fato nos insumos antes de perguntar. Não repete pergunta já respondida. No máximo cerca de 6 perguntas por área, sem mínimo e sem quota.
3. **Uma decisão:** o usuário escolhe; o agente não deduz decisão humana.
4. **Registro:** grava a decisão no estado da sessão (checkpoint de decisão).
5. **Segue / repensa / mata:** segue para a próxima área, refaz esta, ou descarta o item.

Nada de aprovação em lote. "Não há ambiguidade" não pula a passagem: apresenta a recomendação e valida.

## Anti-AI-slop (nos dois modos)
- Tudo ancorado em insumo, com evidência resumida e sem citação literal inventada.
- Hipótese marcada como hipótese; lacuna como lacuna.
- Nada de números, nomes, sistemas ou fatos fora dos insumos.
- Frases curtas, sem adjetivo de marketing, sem texto de enchimento.
- Menor solução primeiro ([método](metodo/METODO-SKILL-GALT-APP.md)).

## Ao terminar todas as áreas
Os dois modos terminam no mesmo [checkpoint uniforme](checkpoint-repositorio.md).
