# Prompt: rotinas e fluxos de trabalho

Aplique [`base.md`](base.md).

## Rotinas
- Uma rotina é um disparo recorrente (horário ou evento) de um Galt ou de um passo determinístico. Toda rotina segue as seções do padrão (Identidade, Gatilho, Passos classificados, Envio e efeitos externos, Fluxograma, Critérios de pronto, Ligações com as seis categorias, Fatos e fontes, Hipóteses, Lacunas) e os campos "Problema escrito" e "Galt responsável": o gate técnico reprova rotina sem eles. Parta do [pacote genérico](../../../rotinas/catalogo.md), cujos 14 modelos já seguem o [`TEMPLATE-ROTINA.md`](../../../rotinas/construcao/TEMPLATE-ROTINA.md), e use os [exemplos construídos](../../../templates/rotinas/README.md) como referência de nível de detalhe.
- Classifique cada passo como LLM ou determinístico com [`DECISAO-LLM-OU-WORKFLOW.md`](../../../rotinas/construcao/DECISAO-LLM-OU-WORKFLOW.md). Coleta, filtro e contagem são determinísticos; julgamento e redação são LLM.
- O Galt responsável é obrigatório e aponta para um Galt existente em `galts/` (com Galts de apoio quando houver).
- Cada rotina traz a seção "Ligações com as seis categorias" (Galts, skills, rotinas, fluxos, apps, dashboards).
- Só os campos que dependem do cliente ficam como `<preencha>`; o resto vem preenchido do modelo. Dias úteis e fuso de `empresa/alcadas.md`, salvo decisão em contrário.
- Toda saída para terceiros é rascunho até aprovação.

## Fluxos
- Use [`templates/fluxos/_modelo.md`](../../../templates/fluxos/_modelo.md) quando o trabalho atravessa vários executores (Galts, skills, rotinas, apps ou pessoas), com handoffs e gates.
- Cada fluxo aponta os processos de `processos/` que apoia e traz o diagrama.
