
# Fase 01 — Planejamento consolidado do HelpDesk

## Contexto

Estamos um mvp de um sistema seguro de gerenciamento de chamados de suporte técnico.

Priorize simplicidade, funcionalidade, segurança e cumprimento dos critérios de avaliação.

A Fase 00 foi concluída e validada.

Ambiente existente:

- Projeto: `<diretorio-do-projeto>`
- Aplicação: http://localhost:8082
- Docker Compose, Apache, PHP 8.4, MySQL 8.4 e Composer.
- PDO, autoload e extensões PHP validados.
- Containers saudáveis.
- MySQL sem porta publicada no host.
- Arquivos internos protegidos contra acesso HTTP.
- `.env` original preservado.
- `.env.local` configurado e ignorado pelo Git.

Comando de inicialização:

```bash
docker compose --env-file .env.local up -d --build --wait
```

Não reconstrua a infraestrutura nem repita seus testes sem necessidade.

## 1. Fontes

Consulte os materiais relevantes em `docs/source/`, especialmente o AF.pdf.

Utilize os materiais anteriores para incorporar:

- Engenharia de requisitos.
- Histórias de usuário.
- Critérios de aceitação.
- MoSCoW.
- Definição do MVP.
- PRD.
- Backlog técnico acionável.
- Arquitetura proporcional.
- Implementação incremental.
- Skills.
- Menu dinâmico por perfil.
- Design responsivo e acessibilidade.
- Auditoria e validação.

O AF.pdf tem prioridade sobre sugestões dos demais materiais quando houver conflito de escopo.

## 2. Objetivo

Consolidar todo o planejamento necessário para que a próxima fase possa implementar o MVP sem precisar redescobrir requisitos ou tomar decisões estruturais desnecessárias.

Não implemente código de negócio nesta fase.

## 3. Requisitos obrigatórios

Preserve os identificadores RF01–RF05 e RS01–RS10 do enunciado.

O sistema deverá contemplar:

- Cadastro público de funcionários.
- Administrador criado por script de inicialização.
- Login e logout.
- Sessões seguras.
- Menu dinâmico por perfil.
- CRUD de chamados.
- Consulta restrita aos próprios chamados para funcionários.
- Edição e exclusão somente de chamados próprios pendentes.
- Consulta global pelo administrador.
- Alteração de status pelo administrador.
- Resposta administrativa.
- Exclusão administrativa.
- Dashboard com indicadores reais do banco, respeitando permissões.

Considere obrigatórios os dez requisitos de segurança e os doze testes de auditoria definidos no AF.pdf.

Não transforme os desafios adicionais em requisitos obrigatórios.

## 4. Decisões técnicas

Adote uma arquitetura monolítica simples utilizando:

- PHP nativo.
- PDO.
- MySQL.
- Bootstrap 5.
- HTML, CSS e JavaScript.
- Sessões nativas do PHP.
- Docker existente.

Preserve a estrutura atual do repositório.

Evite abstrações excessivas, padrões de projeto desnecessários, frameworks adicionais e dependências sem justificativa.

Utilize componentes compartilhados para conexão, autenticação, autorização, CSRF, validação e escape de conteúdo.

Decisões propostas para o MVP:

- Exclusão física dos chamados.
- Fluxo sequencial: pendente, em atendimento e resolvido.
- Sem reabertura.
- Uma resposta administrativa por chamado, editável pelo administrador.
- Funcionários não podem modificar status, resposta ou proprietário.
- Administradores não precisam abrir chamados.
- Cadastro público sempre cria funcionários.
- Interface responsiva com menu dinâmico.
- Dados exclusivamente fictícios.

Registre essas decisões e diferencie-as dos requisitos explícitos do professor.

## 5. Documentação

Preencha os arquivos existentes sem duplicar conteúdo.

### docs/PRD.md

Inclua:

- Problema, objetivo e público-alvo.
- Escopo do MVP.
- Requisitos funcionais e de segurança.
- Histórias de usuário identificadas.
- Critérios de aceitação objetivos.
- Priorização MoSCoW.
- Regras de negócio.
- Matriz de permissões.
- Funcionalidades fora do escopo.

### PLANEJAMENTO.md

Crie um backlog compacto contendo:

- ID.
- Tarefa.
- Requisito e história relacionados.
- Prioridade.
- Dependências.
- Critérios de aceitação.
- Forma de verificação.
- Status.

Organize o projeto em quatro fases:

- Fase 00: infraestrutura — concluída.
- Fase 01: planejamento.
- Fase 02: implementação.
- Fase 03: auditoria e entrega.

### docs/ARQUITETURA.md

Documente:

- Arquitetura proposta.
- Responsabilidades das pastas.
- Páginas e rotas necessárias.
- Fluxo das requisições.
- Controle de acesso.
- Modelagem relacional de users e tickets.
- Campos, tipos, chaves, restrições e valores padrão.
- Justificativas das decisões relevantes.

Não execute a modelagem SQL ainda.

### docs/DECISOES.md

Preserve o conteúdo da Fase 00 e acrescente apenas novas decisões relevantes, alternativas e consequências.

### docs/RASTREABILIDADE.md

Crie uma matriz relacionando requisitos, histórias, tarefas e testes.

Evite requisitos obrigatórios sem cobertura.

### SEGURANCA.md

Documente os controles planejados para RS01–RS10.

Diferencie controles existentes de controles ainda não implementados.

### TESTES.md

Preserve os resultados da infraestrutura.

Acrescente os doze testes obrigatórios do professor como pendentes.

Planeje também testes funcionais básicos de autenticação, CRUD e dashboard.

Não invente evidências ou resultados.

## 6. Skills

Preencha as duas skills existentes de forma concisa e reutilizável.

### skills/php-bootstrap/SKILL.md

Oriente a criação de páginas PHP com:

- Bootstrap 5.
- Componentes reutilizáveis.
- Formulários responsivos.
- Validação no servidor.
- Escape de conteúdo.
- Mensagens de feedback.
- Acessibilidade.
- Menu dinâmico por perfil.

### skills/helpdesk/SKILL.md

Oriente a implementação das regras específicas:

- Autenticação.
- Autorização.
- Propriedade dos chamados.
- Fluxo de atendimento.
- Permissões por perfil e status.
- Validação.
- Segurança.
- Testes e critérios de conclusão.

Não repita todo o PRD dentro das skills. Utilize referências aos documentos existentes.

## 7. Design

Preencha PRODUCT.md e DESIGN.md com uma proposta simples:

- Sistema interno institucional.
- Interface limpa e orientada à produtividade.
- Sidebar responsiva.
- Dashboard com indicadores.
- Listagem de chamados.
- Formulários com mensagens claras.
- Identificação visual de prioridade e status.
- Estados vazios, erros e confirmações.
- Contraste adequado e navegação por teclado.

Não invista tempo em animações, efeitos decorativos ou identidade visual complexa.

A revisão com Impeccable será realizada na Fase 03.

## 8. Restrições

- Não altere a infraestrutura validada.
- Não altere a porta 8082.
- Não modifique credenciais.
- Não exponha o banco.
- Não apague volumes.
- Não implemente funcionalidades nesta fase.
- Não instale dependências desnecessárias.
- Não invente requisitos ou resultados.
- Não declare aprovação humana sem confirmação.
- Não execute commit ou push automaticamente.

## 9. Economia de tokens

- Faça leituras e buscas direcionadas.
- Reaproveite informações já disponíveis.
- Evite repetir análises da Fase 00.
- Evite duplicação entre documentos.
- Utilize documentação objetiva e proporcional ao MVP.
- Limite logs e saídas.
- Não execute testes de infraestrutura já validados sem alterações que os justifiquem.
- Encerre ao atingir os critérios de aceitação.
- Não comprometa segurança ou qualidade para economizar tokens.

## 10. Critérios de conclusão

- Todos os requisitos obrigatórios documentados.
- MVP claramente definido.
- Histórias e critérios de aceitação verificáveis.
- Backlog priorizado e sem dependências circulares.
- Arquitetura proporcional ao projeto.
- Modelagem relacional definida.
- Matriz de permissões completa.
- Requisitos de segurança cobertos.
- Doze testes obrigatórios planejados.
- Skills preenchidas.
- Contexto de produto e design definidos.
- Infraestrutura existente preservada.

Atualize AGENTS.md e PROMPTS.md para refletir o planejamento simplificado.

Ao finalizar, apresente somente:

1. Resumo do planejamento.
2. Arquivos modificados.
3. Decisões relevantes.
4. Contradições ou pendências encontradas.
5. Situação dos critérios de aceitação.
6. Sugestão de commit.

Encerre a fase e aguarde autorização para implementar.

> Documento histórico sanitizado para publicação na REV02: somente referências pessoais de ambiente foram substituídas; objetivos, requisitos, decisões e resultados técnicos foram preservados.
