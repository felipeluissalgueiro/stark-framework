# Templates do G4 Framework

O LLM do Framework gera a solução do cliente **em cima destes templates**. A Factory (`factory/`, opcional) não gera nada: só entrega insumos com evidência. Ver [`docs/ARQUITETURA.md`](../docs/ARQUITETURA.md).

## As seis categorias de template

| # | Categoria | Onde está o template | O que vira no repo do cliente |
|---|---|---|---|
| 1 | Galts (personas) | [`galts/_modelo.md`](../galts/_modelo.md) e os 12 Galts genéricos em [`galts/`](../galts/README.md) | `galts/<id>.md`: personas adaptadas ao cliente. Os Galts são essas personas; não há pasta separada. |
| 2 | Skills | [`templates/skills/_modelo/SKILL.md`](skills/_modelo/SKILL.md) | `skills/<id>/SKILL.md` |
| 3 | Rotinas | [`templates/rotinas/`](rotinas/README.md): TEMPLATE-ROTINA e o [pacote genérico](../rotinas/catalogo.md) | `rotinas/<id>.md` |
| 4 | Fluxos de trabalho | [`templates/fluxos/_modelo.md`](fluxos/_modelo.md) | `fluxos/<id>.md` |
| 5 | Apps | [`templates/apps/app-builder/`](apps/app-builder/00-LEIA-ME-modelo.md) | `apps/<id>/00-LEIA-ME.md` … `04-adr-stack.md` |
| 6 | Dashboards | [`templates/dashboards/_modelo.md`](dashboards/_modelo.md) | `dashboards/<id>.md` |

A sétima área, **processos do cliente**, não é um template de solução: é o retrato de como o trabalho funciona hoje, em diagramas Mermaid. Ver [`processos/`](../processos/README.md).

## Regras comuns a todo item gerado
1. **Ancorado nos insumos.** Cada item cita `insumos_origem` (pelo menos um) e um resumo da `evidencia`, com palavras próprias e sem citação literal inventada.
2. **Hipótese marcada.** O que for só boa prática, sem processo descrito, leva `hipotese: true` e diz o que confirmar com o cliente.
3. **Nada inventado.** Nada de números, nomes de pessoas, sistemas ou fatos fora dos insumos. Conexões só com sistemas que o cliente já usa (`empresa/perfil.md` → sistemas).
4. **Lacuna explícita.** O que os insumos não descrevem vira lacuna, nunca etapa inventada.
5. **Menor solução primeiro.** Ordem de decisão: melhoria de processo → integração com ferramenta que o cliente já usa → skill → Galt → app/dashboard. Ver [`framework/metodo/METODO-SKILL-GALT-APP.md`](../framework/metodo/METODO-SKILL-GALT-APP.md).
6. **Gate técnico.** Apps e dashboards seguem o [system design do G4](../docs/SYSTEM-DESIGN-G4.md) e passam por `scripts/gate_tecnico.py`.

## Convenção de Galts por cliente
- **1 Galt líder** (coordenação: contexto, prioridades, encaminhamento e continuidade), que responde à instância da empresa que decide (ex.: Diretoria).
- **1 Galt por departamento** do mapa, cobrindo todos os processos daquele departamento.
- Skills ficam ligadas a departamento, Galt e processo. Skill é a maior categoria.

## Quando nenhum template serve
Siga [`templates/_novo-template.md`](_novo-template.md). O template novo entra neste repositório por PR, com o mesmo padrão (campos, regras anti-slop, gate técnico), antes de ser usado no cliente.
