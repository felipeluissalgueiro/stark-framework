# Processo: <nome>

- **ID:** `proc-<area>-NN`
- **Área:** <preencha: área ou função; sem nome de pessoa se não for preciso>
- **Objetivo:** <preencha>
- **Gatilho (o que inicia):** <preencha>
- **Fim (o que encerra e quem recebe):** <preencha>
- **Sistemas usados:** <preencha: só sistemas que o cliente já usa e que os insumos citam>
- **Cobertura:** completa no recorte | parcial | a validar
- **insumos_origem:** <formulario_processos | onboarding | entrevista | ...>
- **Evidência:** <resumo, com palavras próprias, do que nos insumos sustenta este retrato>

## Como funciona hoje
<preencha: um parágrafo, sem a solução>

## Etapas (só as descritas, na ordem)
1. <preencha>

## Dores e gargalos citados
- <preencha: id da dor nos insumos e a descrição>

## Diagrama (estado atual)
```mermaid
flowchart TD
  A[Gatilho] --> B[Etapa 1]
  B --> C{Decisão}
  C -- sim --> D[Etapa 2]
  C -- não --> E[Exceção]
  D --> F[Fim]
```

Regras do diagrama: `flowchart TD` ou `flowchart LR`; mesmas etapas da lista; decisões entre chaves; rótulos curtos; **sem** `click`, links, HTML nem diretivas `%%{ }%%`.

## Lacunas
- <o que os insumos não explicam e precisa ser confirmado com o cliente>
