---
id: <departamento>-<verbo>-<objeto>
nome: <Verbo + objeto>
departamento_id: <id do departamento no mapa>
galt_id: <Galt do departamento, ou o líder para skills de coordenação>
processo_id: <proc-... do mapa, ou null se for boa prática>
insumos_origem: [<venda | onboarding | aprofundamento | process_ai | formulario_processos | entrevista>]
hipotese: false
---

# Skill: <nome>

## Quando usar (gatilho)
<preencha: o evento ou pedido que dispara a skill>

## Quando não usar
<preencha: casos parecidos que pertencem a outra skill, ou que pedem pessoa>

## Entradas (1 a 8)
- <preencha: dado, arquivo ou mensagem e de onde vem>

## Passo a passo (2 a 10 passos verificáveis)
1. <preencha>
2. <preencha>

## Saída verificável
<preencha: o que entrega, em que formato e onde registra>

## Limites (1 a 6)
- Não envia, publica, apaga, paga nem concede acesso sem ordem humana explícita.
- <preencha: alçadas específicas>

## Diagrama
```mermaid
flowchart TD
  A[Gatilho] --> B[Passo 1]
  B --> C{Confere?}
  C -- sim --> D[Saída]
  C -- não --> E[Escala para pessoa]
```

## Indicadores de retorno (1 a 3)
| Indicador | O que é | Como calcula | Meta | Fonte da meta |
|---|---|---|---|---|
| <preencha> | <preencha> | <preencha> | <preencha> | insumo \| estimativa |

## Fatos e fontes
- <preencha: fato — insumo de origem>

## Hipóteses
- <preencha ou "nenhuma">

## Lacunas
- <preencha ou "nenhuma">
