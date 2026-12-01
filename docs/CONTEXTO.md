
A atividade final é um **Sistema Seguro de Gerenciamento de Chamados de Suporte Técnico**. Ela foi concebida como uma revisão integradora da disciplina de Desenvolvimento Full Stack, reunindo planejamento, engenharia de requisitos, desenvolvimento incremental, banco de dados, interfaces, autenticação, autorização e auditoria de segurança.

Minha proposta é utilizarmos os materiais anteriores como metodologia de desenvolvimento, tendo o `AF.pdf` como fonte principal dos requisitos do produto. Assim, não vamos simplesmente pedir ao Codex que crie um CRUD: vamos estruturar um projeto completo, rastreável, testável e documentado.

# **1. Consolidação dos materiais da disciplina**

| Material                                     | Aplicação no projeto final                                      |
| -------------------------------------------- | ----------------------------------------------------------------- |
| Introdução à nova programação           | Desenvolvimento assistido por IA                                  |
| Aula 02 — Planejamento do sistema           | Problema, público-alvo, histórias de usuário, MVP e MoSCoW     |
| AC02 — Portfólio                           | Documentação, critérios de aceitação e backlog acionável    |
| Prompts de PHP e Bootstrap                   | Formulários e interfaces responsivas                             |
| Impeccable                                   | Análise crítica, acessibilidade, `PRODUCT.md` e `DESIGN.md` |
| Do PRD ao Plano de Implementação           | Arquitetura, dependências e rastreabilidade                      |
| Banco de Dados e Implementação Incremental | MySQL, PDO, CRUD e validação                                    |
| AF.pdf                                       | Requisitos funcionais, segurança, testes e entrega final         |

Os materiais anteriores estabelecem três princípios que devemos preservar:

- Nenhuma funcionalidade sem requisito e critério de aceitação.
- Nenhuma tarefa considerada concluída sem evidência de funcionamento.
- Nenhuma sugestão da IA considerada aprovada automaticamente.

Isso está especialmente explícito nas orientações de planejamento técnico e implementação incremental.&#x20;

11_Do-PRD-ao-Plano-de-Implementacao.pdf

12_Banco-de-Dados-e-Implementacao-Incremental.pdf

# **2. Requisitos acumulados das atividades anteriores**

O HTML `1.Curso` apresenta a sequência de atividades do semestre. A partir dela, podemos organizar o desenvolvimento final da seguinte maneira:

| Atividade anterior                     | Aplicação na atividade final              |
| -------------------------------------- | ------------------------------------------- |
| AC01 — Definições do projeto        | Definição do problema e escopo            |
| AC02 — Planejamento e implementação | Histórias de usuário, MVP e MoSCoW        |
| Edição de páginas com IA            | Componentes reutilizáveis                  |
| Tornando seu site impecável           | Sistema visual e experiência do usuário   |
| Recuperação de um projeto existente  | Revisão e refatoração                    |
| Gerando código PHP com IA             | Formulários e processamento                |
| Definição de requisitos              | `PRD.md`                                  |
| Criação de Skills — Parte 1         | Skill de desenvolvimento PHP e Bootstrap    |
| Criação de Skills — Parte 2         | Skill específica do sistema de chamados    |
| Evoluindo seu projeto                  | Arquitetura e backlog técnico              |
| CRUDs do seu projeto                   | Persistência e implementação incremental |
| Atividade Final                        | Integração, segurança e validação      |

# **3. Definição inicial do projeto**

# **HelpDesk**

Sistema interno de gerenciamento de chamados

**Problema:** solicitações de suporte técnico realizadas por mensagens dispersas dificultam o acompanhamento, a organização e a resolução dos problemas.

**Objetivo:** centralizar a abertura, o gerenciamento e o acompanhamento de chamados, garantindo a confidencialidade dos registros e o controle de acesso.

**Público-alvo:** funcionários e administradores responsáveis pelo suporte técnico de uma empresa.

**Proposta visual:** interface institucional, minimalista, responsiva e orientada à produtividade.

## **4. Stack tecnológica proposta**

Considerando o enunciado e os padrões utilizados nas atividades anteriores:

| Camada                    | Tecnologia              |
| ------------------------- | ----------------------- |
| Front-end                 | HTML5, CSS3, JavaScript |
| Interface                 | Bootstrap 5             |
| Back-end                  | PHP 8.4                 |
| Servidor web              | Apache                  |
| Banco de dados            | MySQL 8.4               |
| Acesso ao banco           | PDO                     |
| Infraestrutura            | Docker Compose          |
| Autenticação            | Sessões nativas do PHP |
| Testes de integração    | PHPUnit                 |
| Testes de navegador       | Playwright              |
| Design                    | Impeccable              |
| Versionamento             | Git e GitHub            |
| Agente de desenvolvimento | Codex ou OpenCode       |

Não vejo necessidade de Laravel, React, Redis, microsserviços ou APIs REST neste projeto. Uma arquitetura monolítica modular é suficiente e permite concentrar os esforços na segurança.

# **5. Requisitos funcionais**

Preservaremos os identificadores originais do `AF.pdf`, subdividindo-os posteriormente em histórias de usuário e critérios de aceitação.

| ID     | Requisito                              | Prioridade |
| ------ | -------------------------------------- | ---------- |
| RF01   | Cadastro de funcionários              | Must       |
| RF02   | Login, logout e sessões               | Must       |
| RF03   | Gerenciamento de chamados              | Must       |
| RF04   | Fluxo de atendimento                   | Must       |
| RF05   | Painel de acompanhamento               | Must       |
| RF06\* | Menu dinâmico por perfil              | Must       |
| RF07\* | Pesquisa e filtragem                   | Should     |
| RF08\* | Paginação                            | Could      |
| RF09\* | Histórico de auditoria                | Should     |
| RF10\* | Bloqueio temporário de login          | Should     |
| RF11\* | Expiração de sessão por inatividade | Should     |

Os identificadores com asterisco são extensões propostas. O menu dinâmico recupera a atividade anterior de criação de Skills; os demais são desafios adicionais previstos no enunciado final.&#x20;

AF.pdf

AF.pdf

## **6. Matriz de autorização**

Esta será uma das partes centrais do PRD.

Permitido

Negado

| **Operação**              | **Visitante** | **Funcionário** | **Admin** |
| --------------------------------- | ------------------- | ---------------------- | --------------- |
| Cadastro público                 |                     |                        |                 |
| Login                             |                     |                        |                 |
| Logout                            |                     |                        |                 |
| Abrir chamado                     |                     |                        |                 |
| Consultar próprios chamados      |                     |                        |                 |
| Consultar chamados de terceiros   |                     |                        |                 |
| Editar próprio chamado pendente  |                     |                        |                 |
| Excluir próprio chamado pendente |                     |                        |                 |
| Excluir chamado em atendimento    |                     |                        |                 |
| Excluir chamado resolvido         |                     |                        |                 |
| Alterar status                    |                     |                        |                 |
| Responder chamado                 |                     |                        |                 |
| Painel individual                 |                     |                        |                 |
| Painel global                     |                     |                        |                 |
| Atribuir perfil administrativo    |                     |                        |                 |

O administrador será criado exclusivamente pelo script de inicialização. Não haverá interface para promoção de funcionários.

## **7. Fluxo de atendimento**

Proposta de transições sequenciais, sem retrocesso ou reabertura no MVP.

# **8. Requisitos de segurança**

Todos os dez requisitos de segurança do enunciado serão classificados como **Must have**.

| ID   | Segurança                    | Implementação                             |
| ---- | ----------------------------- | ------------------------------------------- |
| RS01 | Proteção de senhas          | `password_hash()` e `password_verify()` |
| RS02 | Páginas privadas             | Middleware de autenticação                |
| RS03 | Autorização                 | RBAC                                        |
| RS04 | SQL Injection                 | PDO parametrizado                           |
| RS05 | XSS                           | Escape de saída HTML                       |
| RS06 | IDOR                          | Verificação de propriedade                |
| RS07 | CSRF                          | Tokens de sessão                           |
| RS08 | Segurança de sessão         | Regeneração e invalidação               |
| RS09 | Validação                   | Validação obrigatória no servidor        |
| RS10 | Escalonamento de privilégios | Perfil definido exclusivamente no servidor  |

A segurança será incorporada durante a implementação de cada funcionalidade, e não adicionada somente ao final. A auditoria posterior verificará se os controles realmente funcionam.

# **9. Arquitetura proposta**

## **Estrutura do repositório**

```
helpdesk/
├── public/
│   ├── index.php
│   └── assets/
│       ├── css/
│       └── js/
├── src/
│   ├── Config/
│   ├── Controllers/
│   ├── Middleware/
│   ├── Repositories/
│   ├── Services/
│   ├── Security/
│   └── Validators/
├── templates/
│   ├── components/
│   ├── auth/
│   ├── employee/
│   └── admin/
├── database/
│   ├── schema.sql
│   └── seed.php
├── tests/
│   ├── Unit/
│   ├── Integration/
│   └── E2E/
├── skills/
│   ├── php-bootstrap/
│   │   └── SKILL.md
│   └── helpdesk/
│       └── SKILL.md
├── docs/
│   ├── PRD.md
│   ├── ARQUITETURA.md
│   ├── DECISOES.md
│   └── VALIDACAO_INDIVIDUAL.md
├── README.md
├── PLANEJAMENTO.md
├── SEGURANCA.md
├── TESTES.md
├── PROMPTS.md
├── PRODUCT.md
├── DESIGN.md
├── AGENTS.md
├── Dockerfile
├── compose.yaml
├── composer.json
├── .env.example
└── .gitignore
```

Essa estrutura incorpora tanto os entregáveis obrigatórios da atividade final quanto as práticas das atividades anteriores.

# **10. Modelagem inicial do banco**

Relacionamento obrigatório: um usuário pode possuir vários chamados.

Decisões iniciais: e-mail único, chave estrangeira obrigatória, status pendente por padrão, categorias e prioridades restritas a valores válidos e senha armazenada exclusivamente como hash.

O modelo corresponde às entidades propostas nas páginas 3 e 4 do enunciado.&#x20;

AF.pdf

# **11. Backlog macro e etapas**

| Fase | Atividade                           | Tempo previsto no enunciado |
| ---- | ----------------------------------- | --------------------------- |
| F01  | Requisitos, PRD e planejamento      | 10 min                      |
| F02  | Docker, modelagem e inicialização | 15 min                      |
| F03  | Cadastro, autenticação e sessões | 25 min                      |
| F04  | CRUD, painel e autorização        | 30 min                      |
| F05  | Auditoria e correções             | 25 min                      |
| F06  | Validação e documentação        | 15 min                      |
| F07  | Funcionalidades adicionais          | Opcional                    |

Cada fase terá tarefas menores, dependências, critérios de aceitação e condições de saída.

Também utilizaremos a estratégia de economia de tokens nos agentes: leitura direcionada de arquivos, reaproveitamento de resultados, limitação de logs, ausência de testes redundantes e encerramento ao atingir os critérios de aceite.

# **12. Estratégia de testes**

O enunciado estabelece 12 testes obrigatórios de segurança.

Aprovados

# **0**

Reprovados

# **0**

Não testados

# **12**

01\. Acesso sem autenticação

Não testado

02\. Credenciais inválidas

Não testado

03\. Armazenamento seguro de senhas

Não testado

04\. IDOR — acesso a registros de terceiros

Não testado

05\. Escalonamento de privilégios

Não testado

06\. Acesso administrativo indevido

Não testado

07\. Manipulação de status

Não testado

08\. SQL Injection

Não testado

09\. Cross-Site Scripting (XSS)

Não testado

10\. CSRF

Não testado

11\. Restrição de edição e exclusão

Não testado

12\. Encerramento da sessão

Não testado

&#x20;Copiar resultados

Além desses testes, proponho testes automatizados para os fluxos funcionais, integridade do banco, transições de status e autorização por perfil.

# **13. Critérios de avaliação**

Planejamento e organização

**1.0**

Modelagem do banco

**1.0**

Implementação funcional e CRUD

**2.0**

Autenticação e autorização

**2.0**

Demais requisitos de segurança

**2.0**

Testes e validação

**1.0**

Uso consciente da IA

**1.0**

**Total**

## **10,0**

Observe que **40% da nota está diretamente relacionada à segurança, autenticação e autorização**. Não devemos gastar tempo excessivo com design antes de validar esses requisitos.

# **14. Ordem de produção dos documentos**

Antes de iniciar o desenvolvimento com o Codex, proponho a seguinte sequência:

| Ordem | Documento                                          | Situação       |
| ----- | -------------------------------------------------- | ---------------- |
| 1     | Análise dos materiais                             | Concluída       |
| 2     | PRD completo                                       | Pendente         |
| 3     | Arquitetura e decisões técnicas                  | Proposta inicial |
| 4     | Histórias de usuário e critérios de aceitação | Pendente         |
| 5     | Backlog técnico detalhado                         | Pendente         |
| 6     | Skills de desenvolvimento                          | Pendente         |
| 7     | `AGENTS.md`                                      | Pendente         |
| 8     | Prompts de implementação por fase                | Pendente         |
| 9     | Implementação incremental                        | Pendente         |
| 10    | Auditoria de segurança                            | Pendente         |
| 11    | Documentação final e GitHub                      | Pendente         |

## **15. Decisões que precisamos validar**

Antes de consolidar o PRD, existem algumas decisões que o professor não especificou integralmente:

| Questão                                 | Minha proposta                                         |
| ---------------------------------------- | ------------------------------------------------------ |
| Nome do sistema                          | HelpDesk                                               |
| Ambiente                                 | Docker + Apache + PHP + MySQL                          |
| Exclusão de chamados                    | Exclusão física, conforme enunciado                  |
| Reabertura de chamados                   | Não permitir                                          |
| Alterações de status                   | Somente transições sequenciais                       |
| Respostas administrativas                | Uma resposta por chamado, editável pelo administrador |
| Criação de chamados pelo administrador | Não permitir no MVP                                   |
| Interface                                | Sidebar dinâmica por perfil                           |
| Testes                                   | Automatizados e manuais                                |
| Funcionalidades adicionais               | Implementar após validar o MVP                        |

**Limitações da análise:** o HTML do curso é um índice das atividades, não contém todos os enunciados individuais. O HTML de código de exemplo também contém apenas um link para o arquivo original. Portanto, não atribuí requisitos específicos a atividades cujo enunciado completo não está disponível. Nenhum código foi implementado ou testado nesta etapa. O arquivo `ChatGPTMemory.json` também não está entre os arquivos disponibilizados.

Minha sugestão é começarmos agora pelo **PRD completo**, discutindo as regras de negócio e refinando os requisitos antes de gerar os documentos e os prompts de implementação. Assim, teremos um projeto que atende à atividade final e demonstra a metodologia trabalhada durante todo o semestre.
