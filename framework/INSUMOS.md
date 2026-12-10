# Insumos: de onde vem o que o LLM do Framework usa

O núcleo (`framework/`, `templates/`, `galts/`, `rotinas/`, `processos/`, `empresa/`, `scripts/`) **funciona sem a pasta `factory/`**. A Factory é só **uma fonte opcional** de insumos.

## Tipos de insumo (vocabulário do núcleo)
`venda` (call de venda), `onboarding`, `aprofundamento`, `process_ai`, `formulario_processos` (respostas do cliente ao [formulário de processos](../processos/formulario-modelo.md)) e `entrevista` (entrevista guiada pelo agente quando a empresa não tem documento; decisão D-09, Felipe, 09/12/2026).

### Insumo `entrevista`
- **Quando:** a pessoa diz, no passo 2 do [roteiro](../onboarding/ROTEIRO.md), que não tem documento (ou só parte deles). O agente conduz a entrevista uma pergunta por turno.
- **Registro:** `insumos/entrevista-<AAAA-MM-DD>.md`, a partir do modelo [`onboarding/entrevista.modelo.md`](../onboarding/entrevista.modelo.md), com quem respondeu (nome e papel), data e hora com fuso e quem conduziu.
- **Natureza:** as respostas são **relato** da pessoa. Só vira **fato** o que tem documento ou sistema conferido; inferência do agente é **hipótese** marcada. Lacuna com motivo para o que não foi respondido.
- **Uso:** itens gerados a partir da entrevista citam `insumos_origem: [entrevista]`. Se depois chegar um documento que confirma um relato, some o tipo do documento em `insumos_origem`; se contradiz, vira lacuna, não escolha silenciosa.

## Duas fontes, mesma regra
| Fonte | Quando | Onde fica |
|---|---|---|
| **Documentos do cliente** (padrão, sempre disponível) | O usuário traz os documentos que existirem. O LLM do Framework lê e extrai dores, processos e sistemas, citando a origem. | `<pasta de trabalho>/insumos/` (ver [`checkpoint-repositorio.md`](checkpoint-repositorio.md#pasta-de-trabalho-antes-de-o-repositório-do-cliente-existir)) |
| **Saída da Factory** (opcional) | A pasta `factory/` existe neste checkout **e** o usuário escolhe usá-la na [abertura](ABERTURA.md). | `<pasta de trabalho>/factory-saida/insumos.json` (cópia da saída da Factory) |

**A regra é a mesma nas duas fontes:** todo item gerado cita `insumos_origem` (≥ 1 tipo, só de documentos que existem) e `evidencia` (resumo com palavras próprias). O que não tem fonte vira lacuna ou hipótese marcada. Sem insumo nenhum, o agente pergunta ao usuário e registra a lacuna: não inventa.

## O que o núcleo NÃO faz
- Não exige `factory/`, não importa nada de lá e nenhum validador do núcleo (`scripts/`) depende dela.
- Não faz da JEV pré-requisito. Promover a JEV ao núcleo é a decisão D-02 (só por ADR).
