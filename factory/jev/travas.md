# Travas determinísticas da JEV

A JEV **sugere**; a trava e a pessoa decidem. Aplicar antes de gravar a resposta em `insumos.json`:

| # | Condição | Efeito |
|---|---|---|
| T1 | Q5 = "não" (sem quadro ou cadastro compartilhado) | Não sugerir app novo; no máximo skill, Galt ou dashboard só de leitura. |
| T2 | Q6 = "dado sensível ou ainda sem autorização" | Bloquear construção e instalação; no máximo mockup com dado fictício identificado. |
| T3 | Confiança < 0,6 ou diferença < 0,1 entre as duas opções mais prováveis | Não escolher: `valor = null` e marcar "decisão humana". |
| T4 | Resposta = "não identificado nas transcrições" | Vira lacuna em `lacunas[]`. |
| T5 | `cobertura` < 1 | Registrar em `lacunas[]` quais documentos ficaram de fora. |
| T6 | Catálogo de templates já cobre a necessidade | O catálogo vence; a JEV no máximo corrobora ou aponta alternativa. |

Prioridade, meta e o veredito segue / repensa / mata ficam com a pessoa responsável do cliente (ver `empresa/alcadas.md`).
