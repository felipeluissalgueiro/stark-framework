# Criar um template novo

Use quando um item do cliente **não cabe** em nenhuma das seis categorias de [`templates/`](README.md).

## Antes de criar
- Confira se não é uma combinação de templates existentes (ex.: skill + rotina, app + dashboard). Combinação não é template novo.
- Registre o motivo: qual necessidade do cliente, com `insumos_origem` e `evidencia`, não coube e por quê.

## Estrutura mínima de um template novo
| Campo | Conteúdo |
|---|---|
| Nome e id | `templates/<categoria-nova>/_modelo.md` |
| Quando usar / quando não usar | Critério objetivo, comparado às seis categorias |
| Campos obrigatórios | Com `<preencha: ...>` e a pergunta que cada campo responde |
| Fatos e fontes / Hipóteses / Lacunas | Títulos obrigatórios em todo arquivo gerado |
| Revisão humana e parada | Quem confere, quando, e quando escalar |
| Limites | O que o item nunca faz (enviar, apagar, pagar, conceder acesso) |
| Gate técnico | Se gera software ou tela, segue [`docs/SYSTEM-DESIGN-G4.md`](../docs/SYSTEM-DESIGN-G4.md) |

## Fluxo
1. Proposta curta (problema, alternativas consideradas, por que as seis categorias não bastam).
2. Decisão humana registrada como ADR em `docs/adr/` do repo do cliente (ou deste template, se for reutilizável).
3. PR neste template com o `_modelo.md` e um exemplo **sem dado de cliente** (use `<cliente>`).
4. Só depois o LLM do Framework usa o template novo no cliente.
