# Stack e contas do cliente (modelo)

Quais sistemas o cliente usa e por qual conta o agente acessa cada um. **Sem senha, token, chave ou URL com credencial**: só o nome do sistema, o papel da conta e o nome da variável que o harness injeta.

| Sistema | Para quê | Acesso do agente (leitura / escrita / nenhum) | Conta (papel, não pessoa) | Variável no harness | Dono humano |
|---|---|---|---|---|---|
| <preencha> | <preencha> | leitura | <preencha> | <NOME_DA_VARIAVEL ou "nativo do harness"> | <papel> |

- Sistemas citados aqui são a base de `empresa.sistemas_cliente`: Galts, skills, apps e dashboards só se conectam a eles.
- Acesso novo ou ampliação de escopo segue `empresa/alcadas.md`.
