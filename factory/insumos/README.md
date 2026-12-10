# Insumos: os seis tipos (quatro documentos + formulário de processos + entrevista)

| Tipo (`tipo`) | Documento | Observação |
|---|---|---|
| `venda` | Transcrição ou notas da call de venda | O que foi prometido e a dor declarada |
| `onboarding` | Transcrição da reunião de onboarding | Uma transcrição já basta para começar |
| `aprofundamento` | Análise de aprofundamento | Detalhe de processos e sistemas |
| `process_ai` | Estudo de Process AI | Opcional |
| `formulario_processos` | Formulário de processos preenchido pelo cliente | Fonte da área `processos/` |
| `entrevista` | Entrevista guiada pelo agente quando a empresa não tem documento (D-09, 09/12/2026) | Respostas são relato; registro em `insumos/entrevista-<AAAA-MM-DD>.md` ([modelo](../../onboarding/entrevista.modelo.md)). Ver [`framework/INSUMOS.md`](../../framework/INSUMOS.md#insumo-entrevista) |

## Regras
- Registre cada documento com `situacao`: `presente`, `ausente` ou `sem_acesso`. Documento que não existe é **lacuna registrada**, não pasta vazia.
- Guarde os arquivos no repositório de trabalho do cliente (`factory/insumos/<cliente>/`), nunca neste template.
- Nada de link com credencial, token na URL ou contato pessoal. Cite a fonte por descrição e data.
- Ordem de leitura: `aprofundamento` → `onboarding` → `venda` → `process_ai` → `formulario_processos` → `entrevista` (a `entrevista` entra só quando não há documento, ou como complemento).
