# Método: decidir skill × Galt × app × dashboard (menor solução primeiro)

> Adaptado do playbook de método e critérios v1.1 da G4 Factory, sem referências a pessoas, ferramentas internas ou clientes. Pertence ao núcleo do Framework. A Factory (opcional) usa este método para **classificar a dor** (Q8 da JEV); quem gera a solução é o LLM do Framework.

## Saída esperada
Um julgamento classificado (fato, relato, hipótese, proposta ou decisão) com: tipo escolhido, item do catálogo de templates candidato, travas aplicadas e próximo passo. Este método não autoriza instalar no cliente nem publicar nada.

## 1. Seguir a ordem de decisão
Evidência → impacto → alternativa de intervenção → viabilidade → esforço e dependências → próxima ação. Comparar melhoria de processo, integração, automação e IA, permitindo combinações. A tecnologia depende da necessidade e da viabilidade, **sem transformar toda dor em uma aplicação nova**. Conferir cinco dimensões de viabilidade: dados, técnica, regras e controles, operação e adoção, e econômica. Alto potencial com pouca evidência pede investigação antes de construção.

## 2. Escolher o tipo pela menor solução que cobre a rotina
| Tipo | Quando entra |
|---|---|
| Ajuste de processo | A barreira é clareza, acesso ou rotina, não falta de artefato |
| Skill | Resolve uma tarefa pontual dentro da conversa |
| Galt (agente) | Cuida de uma rotina com continuidade: caso recorrente, acionamento, entrada, resultado, revisão humana e ponto de parada |
| Rotina | Disparo recorrente (horário ou evento) de um Galt ou de um passo determinístico |
| Fluxo | O trabalho atravessa vários executores com handoffs e gates |
| Dashboard | Alguém precisa **ver** indicadores para decidir; só leitura |
| App | Só quando é preciso um **registro compartilhado ao longo do tempo** (cadastro, fila, status e histórico) |

Subir de nível só quando o anterior não resolve: reuso → skill → Galt → app. Galt pronto = um caso de teste correto e uma condição de falha segura observada.

## 3. Reusar de propósito
Antes de propor item novo, comparar nesta ordem: melhoria de processo sem software → integração com ferramenta que o cliente já usa → serviço nativo da plataforma → skill ou Galt do catálogo → template existente → construção nova (e, se nenhum template servir, [template novo](../../templates/_novo-template.md)). Skills podem ser reaproveitadas por Galts; apps viram fonte de dados que Galts consultam.

## 4. JEV só sugere
A JEV responde até 8 perguntas tipadas, sob travas determinísticas (`factory/jev/travas.md`, quando a Factory é usada). Prioridade, meta e o veredito segue / repensa / mata ficam com a pessoa responsável (`empresa/alcadas.md`).

## 5. Loop é desenho, não sistema pronto
Ciclo pretendido: insumos do cliente (Factory opcional) → LLM do Framework (gera em cima dos templates) → gate técnico → uso → telemetria → feedback ao catálogo. **Lacuna:** uso, telemetria e feedback não estão implementados neste template.
