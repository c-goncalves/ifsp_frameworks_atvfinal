
# Fase 00 — Inicialização do projeto HelpDesk

## 1. Contexto

O projeto consiste em um sistema interno seguro de gerenciamento de chamados de suporte técnico, com dois perfis de usuários: funcionário e administrador.

Os materiais de consulta estão disponíveis em `docs/source/`. O arquivo `AF.pdf` é a fonte principal dos requisitos obrigatórios. Os demais materiais devem orientar a metodologia de planejamento, documentação, implementação incremental e validação.

Atue como engenheiro de software Full Stack, com experiência em PHP, bancos relacionais, Docker e segurança de aplicações web.

## 2. Objetivo desta fase

Preparar a estrutura inicial do projeto, configurar a infraestrutura Docker, estabelecer os padrões de desenvolvimento e disponibilizar um ambiente funcional para as próximas etapas.

Nesta fase, não implemente as funcionalidades de negócio, autenticação, autorização ou CRUD de chamados.

## 3. Stack obrigatória

Utilize:

- PHP 8.4;
- Apache;
- MySQL 8.4;
- PDO;
- HTML5;
- CSS3;
- JavaScript nativo;
- Bootstrap 5;
- Composer;
- Docker e Docker Compose;
- Git.

Não utilize Laravel, React, Vue, Angular, Tailwind, Node.js como servidor, Redis ou microsserviços.

A arquitetura deverá ser monolítica, modular e proporcional ao escopo acadêmico.

## 4. Análise inicial

Antes de alterar arquivos:

1. Inspecione a estrutura existente do repositório.
2. Identifique os arquivos já criados.
3. Consulte o AF.pdf e os materiais relevantes em docs/source/.
4. Identifique restrições técnicas e entregáveis obrigatórios.
5. Diferencie requisitos expressos pelo professor de decisões técnicas propostas.
6. Preserve arquivos existentes que já estejam corretamente configurados.

Não leia repetidamente os mesmos materiais.

Caso não consiga acessar algum documento, registre a limitação sem inventar seu conteúdo.

## 5. Organização do projeto

Utilize a estrutura existente, respeitando as seguintes responsabilidades:

- public/: único diretório publicamente acessível pelo Apache.
- public/assets/: recursos estáticos.
- src/Config/: configurações e conexão com o banco.
- src/Controllers/: processamento das requisições.
- src/Middleware/: controle de acesso às rotas.
- src/Repositories/: persistência e consultas SQL.
- src/Services/: regras de negócio.
- src/Security/: mecanismos de segurança reutilizáveis.
- src/Validators/: validação de dados.
- templates/: páginas e componentes reutilizáveis.
- database/: scripts SQL e inicialização de dados.
- docker/: configurações de infraestrutura.
- tests/: testes unitários, integração e navegador.
- skills/: instruções especializadas para agentes.
- docs/: documentação técnica.
- docs/source/: materiais originais da disciplina.
- docs/evidencias/: evidências de execução e testes.
- docs/prompts/: histórico dos prompts relevantes.

Não crie classes, abstrações ou arquivos de código sem necessidade concreta.

## 6. Configuração Docker

### 6.1 Dockerfile

Crie um Dockerfile utilizando php:8.4-apache.

Configure:

- extensão PDO MySQL;
- extensão mbstring;
- Composer;
- mod_rewrite;
- DocumentRoot apontando para /var/www/html/public;
- permissões necessárias para execução;
- carregamento da configuração personalizada do PHP e Apache.

Utilize uma configuração simples e reproduzível.

### 6.2 Docker Compose

Configure dois serviços:

**app**

- Apache e PHP;
- container helpdesk-app;
- publicação da porta 8080, restrita ao localhost por padrão;
- montagem do código-fonte para desenvolvimento;
- conexão com o MySQL pela rede interna;
- variáveis de ambiente necessárias;
- healthcheck HTTP;
- inicialização após o banco estar saudável.

**db**

- MySQL 8.4;
- container helpdesk-db;
- volume persistente;
- healthcheck funcional;
- charset utf8mb4;
- usuário de aplicação diferente do root;
- credenciais obtidas exclusivamente por variáveis de ambiente;
- sem publicação da porta do MySQL no host.

Não utilize credenciais fixas diretamente no Dockerfile ou compose.yaml.

Configure o carregamento de database/schema.sql durante a primeira inicialização do banco. Nesta fase, o arquivo deverá permanecer reservado à futura modelagem.

Documente que os scripts de inicialização do MySQL não são executados novamente quando o volume já existe.

Não apague volumes existentes automaticamente.

### 6.3 Apache

Configure docker/apache/vhost.conf para:

- utilizar exclusivamente public/ como DocumentRoot;
- desabilitar listagem de diretórios;
- impedir acesso direto aos arquivos internos;
- permitir o funcionamento da futura aplicação PHP;
- preservar o isolamento dos arquivos de configuração e documentação.

Não exponha .env, src/, database/, docs/, skills/, tests/ ou .git pelo servidor web.

### 6.4 PHP

Configure docker/php/php.ini considerando:

- timezone America/Sao_Paulo;
- UTF-8;
- registro de erros;
- ausência de stack traces e informações sensíveis nas respostas HTTP;
- session.use_strict_mode;
- session.use_only_cookies;
- session.cookie_httponly;
- session.cookie_samesite=Lax;
- configuração de cookie Secure compatível com o ambiente HTTP local e obrigatória quando publicado com HTTPS.

Não considere a configuração inicial de sessão como implementação completa da autenticação.

## 7. Variáveis de ambiente

Crie um .env.example documentando:

- APP_ENV;
- APP_PORT;
- APP_DEBUG;
- APP_URL;
- APP_TIMEZONE;
- DB_HOST;
- DB_PORT;
- DB_DATABASE;
- DB_USERNAME;
- DB_PASSWORD;
- MYSQL_ROOT_PASSWORD.

Utilize valores ilustrativos e não sensíveis no arquivo de exemplo.

Se necessário, gere o .env local com senhas aleatórias. Não exiba os valores das senhas nos logs ou relatórios.

Não sobrescreva um .env existente.

## 8. Versionamento e proteção de arquivos

Configure .gitignore para excluir:

- .env e variantes contendo segredos;
- dependências instaladas pelo Composer;
- node_modules, caso futuramente necessário para testes;
- caches;
- arquivos temporários;
- logs;
- dumps de banco de dados;
- credenciais;
- materiais privados da disciplina em docs/source/;
- evidências que contenham informações sensíveis.

Preserve .env.example e arquivos de configuração reproduzíveis.

Configure .dockerignore para evitar que credenciais, histórico Git, documentos privados e arquivos desnecessários sejam incluídos na imagem.

Não envie arquivos para serviços externos.

## 9. Composer

Configure composer.json com:

- identificação do projeto;
- requisito de versão do PHP;
- extensões necessárias;
- autoload PSR-4 utilizando o namespace HelpDesk;
- configuração compatível com futura instalação do PHPUnit.

Não instale dependências de produção sem necessidade.

## 10. Página inicial temporária

Implemente public/index.php como uma página de verificação do ambiente.

A página deverá:

- identificar o projeto HelpDesk;
- confirmar que Apache e PHP estão funcionando;
- verificar a conexão com MySQL;
- apresentar o resultado da conexão sem expor credenciais;
- retornar código HTTP apropriado em caso de falha;
- utilizar HTML semântico e Bootstrap 5.

Não utilize phpinfo().

Não crie dados fictícios de chamados, painéis simulados ou funcionalidades de negócio nesta fase.

Identifique claramente essa página como temporária.

## 11. Configuração dos agentes

Preencha AGENTS.md com as seguintes regras:

- O AF.pdf é a fonte primária dos requisitos.
- O PRD aprovado orientará a implementação.
- Preserve os identificadores RF01–RF05 e RS01–RS10.
- Não implemente funcionalidades fora do backlog autorizado.
- Trabalhe incrementalmente.
- Segurança deve ser considerada durante todas as etapas.
- Todas as permissões devem ser verificadas no back-end.
- Não considere ocultação de elementos da interface como mecanismo de autorização.
- Não altere funcionalidades já validadas sem justificativa.
- Registre decisões e alterações relevantes.
- Não invente resultados de testes.
- Não utilize dados ou credenciais reais.
- Aguarde autorização antes de avançar para outra fase.

As skills específicas de desenvolvimento PHP/Bootstrap e HelpDesk serão elaboradas em uma etapa posterior. Preserve seus arquivos como placeholders identificados.

## 12. Documentação inicial

Prepare os arquivos de documentação, deixando explícito o que está concluído, proposto ou pendente.

README.md:

- descrição do projeto;
- tecnologias;
- estrutura;
- configuração do ambiente;
- comandos Docker;
- instruções de execução;
- procedimentos de diagnóstico;
- situação atual do desenvolvimento.

PLANEJAMENTO.md:

- fase atual;
- objetivo;
- tarefas de infraestrutura;
- critérios de aceitação;
- dependências;
- status real.

PROMPTS.md:

- referência ao prompt desta fase;
- objetivo;
- resultados obtidos;
- decisões propostas pela IA;
- pendências de validação humana.

docs/DECISOES.md:

- decisões técnicas tomadas;
- justificativas;
- alternativas consideradas;
- consequências.

TESTES.md:

- procedimentos realizados;
- resultados observados;
- testes pendentes.

SEGURANCA.md:

- medidas de infraestrutura efetivamente implementadas;
- limitações;
- controles de segurança ainda não implementados.

Os demais documentos deverão permanecer como estruturas iniciais identificadas. Não produza um PRD definitivo sem a etapa de planejamento correspondente.

Não declare decisões humanas que ainda não foram confirmadas.

## 13. Validação da infraestrutura

Execute os seguintes testes quando o ambiente permitir:

1. Validar a sintaxe do Docker Compose.
2. Construir a imagem PHP.
3. Inicializar os containers.
4. Confirmar os healthchecks.
5. Verificar as extensões PHP.
6. Confirmar a conexão PDO com MySQL.
7. Acessar a página inicial.
8. Confirmar que o MySQL não possui porta publicada.
9. Verificar que arquivos internos não podem ser acessados via HTTP.
10. Verificar que o .env não será versionado.
11. Validar a configuração e o autoload do Composer.

Registre os resultados efetivamente observados.

Se Docker não estiver disponível, registre o bloqueador e não simule a execução.

## 14. Economia de tokens e recursos

Durante toda a execução:

- Faça buscas direcionadas.
- Reaproveite resultados e contexto já obtidos.
- Evite reler arquivos extensos desnecessariamente.
- Não execute testes redundantes.
- Utilize logs resumidos e direcionados.
- Execute novamente apenas os testes afetados por alterações, quando suficiente.
- Não instale ferramentas que não serão utilizadas nesta fase.
- Evite refatorações sem benefício concreto.
- Encerre a execução ao atingir os critérios de aceitação.
- Não comprometa segurança ou qualidade para economizar tokens.

## 15. Critérios de aceitação

A fase será considerada concluída quando:

- A estrutura do projeto estiver organizada.
- Os dois containers estiverem operacionais.
- O Apache servir exclusivamente public/.
- A conexão PHP/MySQL estiver funcionando.
- O banco possuir armazenamento persistente.
- O MySQL não estiver exposto diretamente ao host.
- As credenciais estiverem protegidas.
- Os arquivos internos não estiverem acessíveis via HTTP.
- O Composer estiver configurado.
- As instruções de execução estiverem documentadas.
- Os testes de infraestrutura estiverem registrados.
- Nenhuma funcionalidade de negócio tiver sido implementada prematuramente.

## 16. Entrega da fase

Ao finalizar, apresente um relatório conciso contendo:

1. Arquivos criados e modificados.
2. Decisões técnicas e justificativas.
3. Situação dos containers.
4. Resultados dos testes.
5. Problemas encontrados e correções realizadas.
6. Limitações e pendências.
7. Comandos necessários para executar a aplicação.
8. Sugestão de mensagem para o commit.

Não execute push remoto.

Encerre a atividade após concluir a infraestrutura. Não avance para modelagem, autenticação ou implementação do CRUD.
