# Motor de busca grounded na JEV (protótipo)

## O que é (fato, com fonte na G4 Factory)
- A JEV é um modelo de **decisão**, não de chat: responde perguntas tipadas (`choice`, `predicate`, `score`) com probabilidade e confiança, sem texto livre e sem citação literal.
- Limites conhecidos: até **8 perguntas** e até **32 KiB** de entrada por chamada. Regra desta pasta: **nenhuma chamada passa de 32 KiB (32768 bytes) no total**, somando fatia, cabeçalho e perguntas (cerca de 2,5 KiB). Por isso a fatia de texto fica em 28 KiB (máximo 29 KiB). Hipótese: não está confirmado se o limite da JEV conta as perguntas; a leitura conservadora vale até confirmar.
- Na G4 Factory, a chamada usada é `POST /v1/decisions` do gateway de IA, modelo `typesafe-ai/jev`, com retenção zero de dados.

## Como esta pasta usa a JEV
1. Junta o texto **inteiro** dos insumos presentes, na ordem de [`../insumos/README.md`](../insumos/README.md), e fatia em pedaços de 28 KiB (no máximo 29 KiB e no máximo 12 fatias), sem partir caractere UTF-8 e preferindo quebra de linha. Cada fatia leva o cabeçalho `### <documento> (parte i/n)`.
2. Envia as perguntas de [`perguntas.json`](perguntas.json) para cada fatia e agrega por pergunta (maior probabilidade somada; empate próximo = sem escolha).
3. Se o texto passar do teto, processa o que couber e devolve `cobertura < 1`. **Nunca corta em silêncio.**
4. Aplica as [travas determinísticas](travas.md) antes de gravar em `insumos.json`.

## Chave
Nenhuma chave neste repositório. O harness injeta a credencial pela variável `JEV_API_KEY` (nome sugerido; ver [`docs/HARNESS.md`](../../docs/HARNESS.md)). Sem a variável, `jev.situacao = "indisponivel"`.

## Lacunas
- Há duas descrições do endpoint nas fontes de origem (`/v1/decisions` no gateway e `/v1/systemone` no playbook). Confirmar qual vale antes de implementar o cliente HTTP.
- O cliente HTTP da JEV **não** está implementado nesta pasta: o protótipo define contrato, perguntas, fatiamento e travas. Implementar no harness ou num PR seguinte, dentro de `factory/`.
- Calibração: no piloto de lead scoring a JEV ficou cerca de +20 pontos acima da fórmula determinística. Por isso a trava manda.
