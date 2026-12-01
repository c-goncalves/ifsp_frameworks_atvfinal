
# HelpDesk — Simplificação da arquitetura e reorganização do projeto

## 1. Contexto

O projeto HelpDesk foi inicialmente planejado com uma arquitetura mais complexa e um roadmap de 13 fases.

Entretanto, trata-se de uma atividade acadêmica demonstrativa de Desenvolvimento Full Stack, com escopo reduzido. A arquitetura e a metodologia devem ser proporcionais ao tamanho do projeto.

Precisamos simplificar o planejamento, a estrutura e o desenvolvimento, preservando os requisitos obrigatórios do professor e a infraestrutura já validada.

Atue como engenheiro de software responsável por essa migração, priorizando simplicidade, segurança e manutenção.

## 2. Estado atual

A Fase 00 está concluída.

- Diretório: `<diretorio-do-projeto>`.
- Aplicação: `http://localhost:8082`.
- Docker, Apache, PHP, MySQL e Composer configurados.
- Containers saudáveis.
- PDO, extensões PHP, autoload e sintaxes validados.
- Página temporária operacional, retornando HTTP 200 ou 503 conforme disponibilidade do banco.
- MySQL sem porta publicada.
- Arquivos internos protegidos contra acesso HTTP.
- `.env` original preservado.
- `.env.local` com credenciais locais, ignorado pelo Git.
- Documentação e resultados da infraestrutura registrados.
- Nenhum commit ou push executado.

Comando de inicialização existente:

```bash
mkdir -p vendor
docker compose --env-file .env.local up -d --build --wait
```

Não recrie a infraestrutura, não altere a porta 8082 e não repita testes já concluídos sem justificativa técnica.

## 3. Objetivo da migração

Transformar o planejamento inicial em um MVP acadêmico funcional, reduzindo:

- Quantidade de fases.
- Complexidade arquitetural.
- Abstrações desnecessárias.
- Quantidade de arquivos sem função concreta.
- Duplicação de documentação.
- Dependências externas.
- Consumo de tokens.
- Tempo gasto com planejamento e validações redundantes.

Simplificar não significa remover requisitos funcionais ou controles de segurança obrigatórios.

## 4. Novo roadmap

Substitua o roadmap anterior pelas seguintes quatro fases:

| Fase | Objetivo                           | Status       |
| ---- | ---------------------------------- | ------------ |
| 00   | Infraestrutura e configuração    | Concluída   |
| 01   | Planejamento consolidado           | Em andamento |
| 02   | Implementação incremental do MVP | Pendente     |
| 03   | Auditoria, validação e entrega   | Pendente     |

### Fase 01 — Planejamento

Consolidar PRD, histórias de usuário, critérios de aceitação, MoSCoW, backlog, arquitetura, modelagem, skills e sistema visual.

### Fase 02 — Implementação

Implementar banco de dados, dados fictícios, autenticação, autorização, menu dinâmico, CRUD de chamados e dashboard.

Realizar verificações pontuais durante a implementação, sem interromper a execução para solicitar aprovação humana a cada tarefa interna.

### Fase 03 — Auditoria e entrega

Executar os doze testes obrigatórios de segurança, testes funcionais, correções, revisão visual com Impeccable e documentação final.

As fases continuam sendo pontos de validação humana, mas suas tarefas internas não precisam de prompts independentes.

## 5. Simplificação da arquitetura

Mantenha:

- PHP nativo.
- Apache.
- MySQL.
- PDO.
- Bootstrap 5.
- HTML, CSS e JavaScript.
- Composer existente.
- Docker existente.
- Sessões nativas do PHP.

Adote um monólito modular simples, com páginas PHP renderizadas no servidor e componentes compartilhados.

Não utilize:

- Microsserviços.
- Frameworks adicionais.
- API REST sem requisito explícito.
- ORM.
- Interfaces e classes abstratas sem necessidade concreta.
- Injeção de dependências complexa.
- Camadas redundantes.
- Redis.
- Serviços adicionais de infraestrutura.

Não force a utilização de Controllers, Services, Middleware, Repositories e Validators como camadas independentes.

Utilize funções ou classes compartilhadas quando isso evitar duplicação ou melhorar a segurança.

## 6. Estrutura de referência

Considere a seguinte estrutura simplificada:

```text
atividade_final/
├── public/
│   ├── index.php
│   ├── assets/
│   ├── auth/
│   ├── employee/
│   └── admin/
├── src/
│   ├── Config/
│   ├── Security/
│   └── Repositories/
├── templates/
│   ├── components/
│   └── errors/
├── database/
│   ├── schema.sql
│   └── seed.php
├── docker/
├── tests/
├── skills/
│   ├── php-bootstrap/
│   └── helpdesk/
├── docs/
│   ├── source/
│   ├── evidencias/
│   ├── prompts/
│   ├── PRD.md
│   ├── ARQUITETURA.md
│   ├── DECISOES.md
│   ├── RASTREABILIDADE.md
│   └── VALIDACAO_INDIVIDUAL.md
├── AGENTS.md
├── README.md
├── PLANEJAMENTO.md
├── SEGURANCA.md
├── TESTES.md
├── PROMPTS.md
├── PRODUCT.md
├── DESIGN.md
├── Dockerfile
├── compose.yaml
├── composer.json
├── .env.example
├── .env.local
├── .gitignore
└── .dockerignore
```

A estrutura acima é uma referência, não uma obrigação de reorganizar arquivos que já estejam funcionando.

Antes de realizar alterações:

1. Inspecione a estrutura existente.
2. Identifique arquivos vazios, placeholders e diretórios sem utilização.
3. Verifique referências, imports, autoload e configurações Docker.
4. Remova apenas diretórios ou placeholders comprovadamente desnecessários.
5. Preserve arquivos funcionais e materiais originais.
6. Atualize referências afetadas pela reorganização.
7. Não crie arquivos vazios apenas para reproduzir a árvore proposta.

Não remova arquivos com conteúdo relevante ou dados persistentes.

## 7. Preservação dos requisitos acadêmicos

Utilize o AF.pdf como fonte principal dos requisitos obrigatórios e os materiais anteriores como referência metodológica.

Preserve:

- RF01–RF05.
- RS01–RS10.
- Os doze testes obrigatórios de segurança.
- Histórias de usuário.
- Critérios de aceitação.
- MoSCoW.
- MVP.
- Backlog técnico.
- Modelagem relacional.
- Rastreabilidade.
- Skills de desenvolvimento.
- Menu dinâmico por perfil.
- Documentação de decisões.
- Registro dos prompts utilizados.
- Análise crítica das sugestões da IA.
- Validação individual da aprendizagem.

Não inclua funcionalidades adicionais como obrigatórias.

Pesquisa, paginação, auditoria de ações, bloqueio temporário de login e expiração por inatividade poderão ser avaliados após a conclusão do MVP.

## 8. Simplificação da documentação

Preserve os documentos existentes e atribua a cada um uma responsabilidade específica:

| Documento                    | Responsabilidade                            |
| ---------------------------- | ------------------------------------------- |
| README.md                    | Instalação e execução                   |
| docs/PRD.md                  | Requisitos, histórias, MVP e aceitação   |
| PLANEJAMENTO.md              | Backlog, prioridades, dependências e fases |
| docs/ARQUITETURA.md          | Arquitetura, rotas e banco                  |
| docs/DECISOES.md             | Decisões relevantes e justificativas       |
| docs/RASTREABILIDADE.md      | Requisitos, tarefas e testes                |
| SEGURANCA.md                 | Controles de segurança                     |
| TESTES.md                    | Testes e resultados reais                   |
| PROMPTS.md                   | Histórico de utilização da IA            |
| AGENTS.md                    | Instruções permanentes dos agentes        |
| PRODUCT.md                   | Contexto do produto                         |
| DESIGN.md                    | Padrões visuais                            |
| docs/VALIDACAO_INDIVIDUAL.md | Perguntas da atividade final                |

Evite repetir o mesmo conteúdo em vários documentos. Utilize referências relativas entre arquivos.

Não sobrescreva decisões, evidências ou resultados da Fase 00.

Documentos ainda não elaborados devem permanecer identificados como pendentes, sem inventar resultados.

## 9. Simplificação das skills

Mantenha somente duas skills principais:

### php-bootstrap

Responsável por:

- Páginas PHP.
- Componentes Bootstrap.
- Formulários.
- Responsividade.
- Acessibilidade.
- Validação e feedback.
- Menu dinâmico.
- Escape de conteúdo.

### helpdesk

Responsável por:

- Autenticação.
- Autorização.
- CRUD de chamados.
- Propriedade dos registros.
- Regras de status.
- Permissões por perfil.
- Segurança.
- Critérios de conclusão.

As skills devem ser concisas, referenciar o PRD e evitar duplicação de instruções.

Não instale ferramentas adicionais nesta migração.

## 10. Simplificação dos testes

Não exija PHPUnit, Playwright ou outras ferramentas complexas sem necessidade demonstrada.

Priorize:

- Testes HTTP automatizados, preferencialmente com Python ou ferramentas já disponíveis.
- Verificação direta do banco.
- Testes manuais no navegador.
- Os doze testes obrigatórios de segurança.
- Testes funcionais essenciais.
- Registro de evidências reproduzíveis.

Preserve os resultados existentes da infraestrutura.

Nenhum teste deve ser considerado aprovado sem execução e evidência.

## 11. Atualização do AGENTS.md

Atualize as instruções permanentes para que os próximos agentes:

- Reconheçam a infraestrutura como concluída.
- Respeitem o roadmap simplificado.
- Não recriem configurações existentes.
- Priorizem o MVP.
- Consultem os documentos pertinentes antes de implementar.
- Evitem abstrações excessivas.
- Não adicionem funcionalidades fora do escopo.
- Verifiquem permissões sempre no servidor.
- Trabalhem incrementalmente dentro de cada fase.
- Solicitem intervenção humana apenas em decisões relevantes, conflitos ou bloqueadores.
- Preservem os resultados já validados.
- Atualizem a documentação conforme o desenvolvimento real.

## 12. Economia de tokens e recursos

Estas instruções são permanentes:

- Realize buscas direcionadas.
- Leia somente os arquivos necessários.
- Reaproveite análises e resultados anteriores.
- Evite releituras completas de documentos extensos.
- Não repita testes sem alterações que os justifiquem.
- Limite logs e saídas.
- Evite documentação redundante.
- Evite refatorações puramente estéticas.
- Não instale dependências desnecessárias.
- Apresente relatórios concisos.
- Encerre ao atingir os critérios de aceitação.
- Nunca comprometa segurança ou qualidade para economizar tokens.

## 13. Restrições da migração

- Não altere a porta 8082.
- Não altere credenciais existentes.
- Não apague volumes Docker.
- Não exponha o MySQL.
- Não altere o DocumentRoot validado.
- Não modifique a infraestrutura sem necessidade concreta.
- Não implemente autenticação ou CRUD nesta execução.
- Não execute operações destrutivas.
- Não envie dados para serviços externos.
- Não execute commit ou push automaticamente.

## 14. Critérios de aceitação

A migração estará concluída quando:

- O roadmap anterior estiver substituído pelas quatro fases.
- A Fase 00 permanecer registrada como concluída.
- A arquitetura estiver simplificada.
- Diretórios desnecessários estiverem identificados ou removidos com segurança.
- As referências entre arquivos permanecerem válidas.
- AGENTS.md refletir a nova metodologia.
- A documentação existente estiver preservada.
- Os requisitos obrigatórios permanecerem no escopo.
- A infraestrutura não sofrer regressões.
- O projeto estiver preparado para o planejamento consolidado da Fase 01.

Caso nenhum arquivo executável ou configuração de infraestrutura seja alterado, não reconstrua os containers nem repita toda a bateria de testes.

## 15. Relatório final

Apresente somente:

1. Resumo da migração.
2. Arquivos modificados.
3. Diretórios removidos ou preservados.
4. Decisões técnicas relevantes.
5. Validações necessárias e resultados.
6. Pendências.
7. Sugestão de commit.

Registre esta solicitação em PROMPTS.md.

Encerre a execução após concluir a migração. Não avance automaticamente para a implementação do sistema.

> Documento histórico sanitizado para publicação na REV02: somente referências pessoais de ambiente foram substituídas; objetivos, requisitos, decisões e resultados técnicos foram preservados.
