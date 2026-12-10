# Onboarding guiado

Pasta do roteiro que todo agente segue ao abrir este repositório.

| Arquivo | Para quê |
|---|---|
| [`ROTEIRO.md`](ROTEIRO.md) | Os 13 passos (0 a 12), a pergunta de cada um, o critério de pronto e o validador |
| [`estado.modelo.json`](estado.modelo.json) | Modelo do estado. O estado real fica em `onboarding/estado.json` da pasta de trabalho |
| [`entrevista.modelo.md`](entrevista.modelo.md) | Modelo do insumo `entrevista` (entrevista guiada quando não há documento; D-09) |
| [`../scripts/proximo_passo.py`](../scripts/proximo_passo.py) | Mostra o passo atual e a pergunta; cria o estado (`--iniciar`) e registra decisões (`--concluir`) |

Campos do estado: `empresa` (identificador curto), `contexto` (`template` ou `cliente`), `modo` (`guiado` ou `completo`), `passo_atual`, `concluido`, `passos` (situação de cada passo: `concluido`, `gerado` ou `retomada`, com quem e quando), `decisoes` (passo, decisão, quem decidiu e quando, com fuso) e `proximos_passos`.

No template, o estado fica em `rascunho/<empresa>/onboarding/estado.json` (fora do Git) e vai para o repositório da empresa no checkpoint. No repositório do cliente, `onboarding/estado.json` é versionado. Nunca grave segredo no estado.
