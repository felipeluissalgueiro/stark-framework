# System design do G4 (gate técnico de apps e dashboards)

Todo app ou dashboard gerado pelo LLM do Framework segue estas regras. O gate técnico confere; **gate técnico não é aprovação de publicação, merge ou deploy** (isso segue `empresa/alcadas.md`).

## Regras obrigatórias
1. **Design system do G4:** o app usa o pacote `@g4ai/ds` (tokens, componentes e blocos). Nada de cor, fonte ou componente fora dele quando o DS tiver o equivalente.
2. **Sem credencial no código:** nenhum token, chave ou credencial no código, no `.env` ou em variável `VITE_`. O app não chama a API da fonte direto.
3. **Fontes do G4 OS só leitura:** planilha, CRM e MCP são lidos por `callSourceTool(name, args)` de `src/lib/g4.ts`; ferramenta que escreve é recusada.
4. **Fonte indisponível é estado, não zero:** quando a fonte não responde, mostrar a mensagem (abrir o G4 OS) em vez de dados vazios.
5. **Documentos com evidência:** todo documento do app tem "Fatos e fontes", "Hipóteses" e "Lacunas".
6. **Menor solução:** app só quando há registro compartilhado ao longo do tempo; dashboard só leitura.
7. **Dados de exemplo identificados:** mockups com dados fictícios e a frase "Dados de exemplo".

## Design system `@g4ai/ds` (fatos)
Fonte: pacote `@g4ai/ds` 0.16.0 no npm (público, MIT; repositório `Gestao-Quatro-Ponto-Zero/G4OS-DS`), `docs/guias/instalacao.md` e `AGENTS.md` do pacote.
- Instalação: `npm i @g4ai/ds @base-ui/react lucide-react` e, no Vite, `npm i -D tailwindcss @tailwindcss/vite`.
- Peer deps: react e react-dom 18.2+ ou 19, tailwindcss 4.3+, `@base-ui/react` e `lucide-react`; Node 20+.
- CSS global: `@import "tailwindcss";` e `@import "@g4ai/ds/styles.css";`.
- Raiz: `<html lang="pt-BR" className="ds-app" data-theme="system">`; fonte padrão Figtree pelo token `--ds-font-sans`; tema por `data-theme` e marca do cliente por `data-brand`.
- Só tokens semânticos (`bg-page`, `bg-surface`, `text-ink`, `text-muted`, `border-line`, `bg-primary text-on-primary`, estados ok/amber/rose/info); nenhum hex solto nem cor da paleta do Tailwind.
- Tamanho de texto só na escala do DS (`text-caption`, `text-body`, `text-section`, `text-title`, entre outros).
- Componentes de `@g4ai/ds`: AppShell, Sidebar, Page, PageHeading, Tabs, Button, Card, Badge, Callout, Table, Select, Combobox, DatePicker, Drawer, Modal, ConfirmDialog, Toaster/notify, StateView, Empty, Skeleton, KpiCard, Stepper, entre outros; ícones lucide-react.

## Stack do App Builder
Fonte: `AI_RULES.md` e `package.json` do molde do App Builder do G4 OS (levantados pela G4 Factory).
- React com TypeScript; rotas em `src/App.tsx` com React Router.
- Páginas em `src/pages/` (inicial `src/pages/Index.tsx`) e componentes em `src/components/`.
- Build com Vite.
- Dados no banco local do próprio app (SQL), só por `query` e `transaction` de `src/lib/db.ts`; parâmetros `?`, ids por `RETURNING`, booleanos 0/1 e datas ISO.
- Esquema muda só por migrações em `db/migrations/NNNN_descricao.sql`, em ordem; nunca editar nem apagar migração existente.
- Dados que o usuário cria não vão para localStorage, sessionStorage nem IndexedDB.
- Com a API do app ligada, os dados vão para a nuvem do G4 OS e o acesso é por `src/lib/api.ts`, sem SQL.

## Lacunas conhecidas
- Versão do App Builder e do G4 OS, e o modelo que o App Builder usa, não estão documentados.
- Não está documentado se o App Builder importa pasta ou arquivos `.md`, ou só texto colado (por isso o LEIA-ME manda colar na ordem).
- Regras do modo API (`src/lib/api.ts`) só aparecem quando a API é ligada.
- Login, usuários e permissões dentro do app: como o G4 OS controla o acesso não está documentado.
- Limite de tamanho do pedido no App Builder e custo em créditos por app não estão documentados.
- Como o App Builder consome o `@g4ai/ds` não está documentado.
- Publicação do app fora do G4 OS não está documentada.

## Conferência
`python3 scripts/gate_tecnico.py <pasta-do-cliente>` (e `--modelos` para os modelos deste template). Depois, revisão humana pelo Galt Arquiteto com as famílias aplicáveis de [`QUALITY-GATES.md`](QUALITY-GATES.md).
