# Prompt: skills (a maior categoria)

Aplique [`base.md`](base.md). Cada skill é um procedimento reutilizável que um Galt executa, no formato de [`templates/skills/_modelo/SKILL.md`](../../../templates/skills/_modelo/SKILL.md):

- `id` (ex.: `comercial-qualificar-lead`), `nome` (verbo + objeto), `departamento_id`, `galt_id` (o Galt do departamento, ou o líder para skills de coordenação), `processo_id` (o processo que a ancora).
- `gatilho`, `entradas` (1 a 8), `passos` (2 a 10, numeráveis e verificáveis), `saida`, `limites` (1 a 6), diagrama Mermaid obrigatório.
- Cubra os processos de cada departamento com várias skills, uma por tarefa recorrente: preparar, executar, conferir, registrar, responder, consolidar.
- Piso: 15 skills no total (com menos de 15 processos mapeados, o piso cai para o maior entre o número de processos e 8), nunca menos que o número de Galts + 1; teto: 40. Skills são sempre a maior categoria.
- Skill sem processo descrito (boa prática) vai com `processo_id: null` e `hipotese: true`.
