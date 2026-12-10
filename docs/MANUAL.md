# Manual curto

| # | Tema | Onde |
|---|---|---|
| 1 | Arquitetura | [`ARQUITETURA.md`](ARQUITETURA.md) |
| 2 | Contexto e sessão (abertura, checkpoint, handoff, fechamento) | [`SESSAO.md`](SESSAO.md) |
| 3 | Abertura e modos de construção | [`../framework/ABERTURA.md`](../framework/ABERTURA.md) |
| 4 | Comunicação (destino, confirmação, timeout) | [`SESSAO.md#comunicação-resumo-do-contrato`](SESSAO.md) |
| 5 | Insumos com evidência (documentos do cliente; Factory opcional) | [`../framework/INSUMOS.md`](../framework/INSUMOS.md) |
| 6 | Templates e como criar um novo | [`../templates/README.md`](../templates/README.md) |
| 7 | Processos do cliente | [`../processos/README.md`](../processos/README.md) |
| 8 | Galts, convenção e cadeia de coordenação | [`../galts/README.md`](../galts/README.md), [`GALTS.md`](GALTS.md) |
| 9 | Rotinas (LLM × determinístico) | [`../rotinas/README.md`](../rotinas/README.md) |
| 10 | Gate técnico e quality gates | [`SYSTEM-DESIGN-G4.md`](SYSTEM-DESIGN-G4.md), [`QUALITY-GATES.md`](QUALITY-GATES.md) |
| 11 | Harness e credenciais | [`HARNESS.md`](HARNESS.md), [`../empresa/stack-e-contas.md`](../empresa/stack-e-contas.md) |
| 12 | Preenchimento depois das reuniões | [`COMO-PREENCHER.md`](COMO-PREENCHER.md) |
| 13 | Decisões e pendências (grafia decidida, template do GitHub etc.) | [`DECISOES-EM-ABERTO.md`](DECISOES-EM-ABERTO.md) |
| 14 | ADR (decisões de arquitetura) e RFC (propostas técnicas) | [`adr/README.md`](adr/README.md), [`rfc/README.md`](rfc/README.md) |
| 15 | Documentação completa (componentes, contratos, decisões, operação, lacunas e diagramas) | [`referencia/README.md`](referencia/README.md) |

## Validadores (Python 3 puro)
| Comando | Confere |
|---|---|
| `scripts/varredura.sh --historico` | segredos e dados pessoais na árvore e no histórico |
| `python3 scripts/checar_links.py .` | links relativos |
| `python3 scripts/validar_mermaid.py <pasta>` | diagramas Mermaid |
| `python3 factory/scripts/validar_insumos.py <insumos.json>` | saída da Factory (só se a Factory for usada) |
| `python3 scripts/testes/test_validadores.py` | os próprios validadores (gate, cobertura) |
| `python3 scripts/cobertura.py rascunho/<cliente>` | todas as áreas cobertas (molde e `<preencha>` não contam) |
| `python3 scripts/gate_tecnico.py rascunho/<cliente>` | system design G4 (apps, skills, dashboards, fluxos, Galts e rotinas) |
| `python3 scripts/gate_tecnico.py apps/<id>` | um app só |
