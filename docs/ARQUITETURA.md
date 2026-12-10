# Arquitetura do G4 Framework Template (versão 5)

## Decidido
- **Abertura:** o agente pergunta o modo: criação completa ou entrega guiada em lockstep (método do Dev Workflow). [`framework/ABERTURA.md`](../framework/ABERTURA.md)
- **Criação do repositório do cliente (igual nos dois modos):** depois de cobrir todas as áreas, o agente avisa e pergunta se pode criar; só cria com confirmação explícita. É a entrega final. [`framework/checkpoint-repositorio.md`](../framework/checkpoint-repositorio.md)
- **Seis categorias de template:** Galts (personas), skills, rotinas, fluxos de trabalho, apps e dashboards. [`templates/`](../templates/README.md)
- **Galts são as próprias personas:** sem pasta separada; os modelos de `galts/` são adaptados a cada cliente. [`galts/`](../galts/README.md)
- **Processos do cliente (sétima área):** vêm do formulário de processos e do onboarding; os textos e dados vêm dos documentos do cliente (ou da Factory, se usada), e o LLM do Framework gera os diagramas Mermaid. [`processos/`](../processos/README.md)
- **Factory = camada de pesquisa:** não gera nada; entrega insumos com evidência a partir das dores do cliente nos seis tipos de insumo (quatro documentos + formulário de processos + entrevista, D-09), com o motor grounded na JEV. Pasta `factory/` isolada e **opcional** (protótipo): o núcleo funciona sem ela e não depende dela; o método de decisão mora em `framework/metodo/`. [`framework/INSUMOS.md`](../framework/INSUMOS.md)
- **Quem gera é o LLM do Framework**, em cima dos templates; se nada servir, cria um template novo. [`framework/gerador/`](../framework/gerador/README.md)
- **Gate técnico:** tudo o que for gerado segue o system design do G4. [`SYSTEM-DESIGN-G4.md`](SYSTEM-DESIGN-G4.md)
- **Portabilidade:** roda em qualquer harness, sem chave embutida; o harness injeta contexto e credenciais. [`HARNESS.md`](HARNESS.md)

## Proposta (hipótese)
- Promover a JEV ao núcleo do Framework por ADR, só se o protótipo validar.

```mermaid
flowchart LR
  A[Início: o agente pergunta o modo] --> C1[Criação completa]
  A --> C2[Entrega guiada etapa por etapa]
  D[Dores do cliente nos documentos] --> F[Insumos com evidência]
  P[Formulário de processos e onboarding] --> F
  X[Factory via JEV: opcional] -.-> F
  C1 --> L[LLM do Framework]
  C2 --> L
  F --> L
  T[Templates: Galts, skills, rotinas, fluxos, apps, dashboards] --> L
  L --> G[Gera adaptado ao cliente ou cria template novo]
  L --> M[Processos do cliente em Mermaid]
  G --> S[Gate técnico: system design G4]
  M --> S
  S --> Q{Cobri tudo. Posso criar o repositório?}
  Q -- usuário confirma --> R[Repositório do cliente]
  H[Harness injeta contexto e chaves] -.-> L
```

## Camadas de execução
- **Entradas** só trazem pedidos e eventos. **Orquestrador** (do harness) decide quando e qual Galt roda. **Galts** executam com revisão humana. **Base** guarda memória e registro ([`SESSAO.md`](SESSAO.md)). **Caixa de saída**: tudo que sai para terceiros passa por aprovação humana ([`empresa/alcadas.md`](../empresa/alcadas.md)).
