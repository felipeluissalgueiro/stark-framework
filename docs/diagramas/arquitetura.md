# Diagramas de arquitetura (fonte única)

Fonte editável única dos diagramas desta documentação, em Mermaid, que já é o formato do projeto (não há Canvas). Os diagramas de `docs/ARQUITETURA.md`, `framework/README.md` e da Factory continuam sendo a fonte dos seus próprios recortes; os abaixo são a visão consolidada e foram conferidos contra `e5bed1d` em 08/12/2026. Validação: `python3 scripts/validar_mermaid.py docs/`.

Convenções: nós com "(externo)" são integrações fora do template; nós com "(erro)" são caminhos de falha; losangos são decisões reais documentadas nos contratos.

## 1. Componentes
```mermaid
flowchart LR
  subgraph ent[Entradas]
    DOC[Insumos do cliente: venda, onboarding, aprofundamento, Process AI, formulário, entrevista]
    EMP[empresa: perfil, CEO, time, alçadas, stack]
  end
  subgraph pes[Pesquisa opcional]
    FAC[factory: extração e JEV com travas]
    JEV["JEV (externo)"]
    VI[validar_insumos.py]
  end
  RAS[rascunho do cliente: pasta de trabalho fora do Git]
  subgraph ger[Geração]
    FW[framework: abertura, cobertura, gerador]
    TPL[templates: seis categorias]
    GAL[galts: 12 personas genéricas]
    ROT[rotinas: 14 categorias]
    PRC[processos: retrato em Mermaid]
  end
  subgraph con[Conferência]
    SC[scripts: varredura, links, Mermaid, cobertura, gate]
    CI[ci: verificações, pendente de ativação]
  end
  H["Harness (externo): contexto, credenciais e conectores"]
  R["Repositório do cliente (externo)"]
  DOC --> RAS
  DOC -.-> FAC
  FAC -.-> JEV
  FAC --> VI
  VI -.-> RAS
  RAS --> FW
  EMP --> FW
  TPL --> FW
  GAL --> FW
  ROT --> FW
  FW --> PRC
  FW --> RAS
  RAS --> SC
  SC --> R
  CI -.-> SC
  H -.-> FW
```

## 2. Fluxo de negócio: do insumo ao repositório do cliente
```mermaid
flowchart TD
  A[Abertura: criar a pasta de trabalho e perguntar o modo] --> B[Levantar documentos do cliente]
  B --> B2{Usar a Factory opcional?}
  B2 -- sim --> C{validar_insumos.py passou?}
  C -- não --> C1["Corrigir extração (erro)"]
  C1 --> C
  B2 -- não --> E{Modo escolhido na abertura}
  C -- sim --> E
  E -- completo --> F[Gerar todas as áreas]
  E -- guiado --> G[Área por área: artefato, grill, decisão, registro]
  F --> H[cobertura.py e gate_tecnico.py na pasta de trabalho]
  G --> H
  H --> I{Passou?}
  I -- não --> G
  I -- sim --> J{Usuário confirma criar o repositório?}
  J -- não ou ambíguo --> G
  J -- sim, explícito --> K[Repositório privado do cliente, sem fork, recebe a pasta de trabalho]
  K --> L[Merge, publicação, envio e acesso seguem as alçadas]
```

## 3. Decisões que controlam o fluxo
```mermaid
flowchart TD
  A[Dor com evidência] --> B{Ajuste de processo resolve?}
  B -- sim --> P[Melhoria de processo]
  B -- não --> C{Integração com sistema que o cliente já usa resolve?}
  C -- sim --> I[Integração]
  C -- não --> D{Tarefa pontual na conversa?}
  D -- sim --> S[Skill]
  D -- não --> E{Rotina com continuidade?}
  E -- sim --> G[Galt com rotina]
  E -- não --> F{Precisa de registro compartilhado ao longo do tempo?}
  F -- sim --> AP[App com gate do system design]
  F -- não --> DB[Dashboard só leitura ou investigar antes]
  T1{Trava JEV: dado sensível ou sem autorização?} -- sim --> BL["Bloquear construção (erro)"]
  T1 -- não --> A
```
