
# Fase 02 — Implementação incremental do MVP HelpDesk

## 1. Contexto

Estado atual:

- Fase 00: infraestrutura concluída.
- REV01: simplificação arquitetural concluída.
- Fase 01: planejamento técnico concluído, sujeito à aprovação humana.
- Fase 02: implementação.
- Fase 03: auditoria e entrega.

Ambiente existente:

- Diretório: `<diretorio-do-projeto>`.
- Aplicação: http://localhost:8082.
- PHP, Apache, MySQL, PDO, Composer e Docker Compose.
- Arquitetura monolítica simplificada.
- Containers e infraestrutura previamente validados.
- Credenciais locais em `.env.local`.

Esta solicitação autoriza a implementação e as decisões descritas abaixo, desde que enviada após a aprovação humana do planejamento.

## 2. Fontes de referência

Consulte inicialmente:

- AGENTS.md.
- PLANEJAMENTO.md.
- docs/PRD.md.
- docs/ARQUITETURA.md.
- docs/DECISOES.md.
- docs/RASTREABILIDADE.md.
- SEGURANCA.md.
- TESTES.md.
- PRODUCT.md.
- DESIGN.md.
- As duas skills existentes.

Utilize o AF.pdf como fonte primária dos requisitos em caso de dúvida ou conflito.

Reaproveite o planejamento existente. Não reinicie a engenharia de requisitos.

## 3. Decisões autorizadas

- Exclusão física dos chamados.
- Fluxo sequencial: pendente → em atendimento → resolvido.
- Sem reabertura ou retrocesso de status.
- Resposta administrativa única e editável.
- Resposta administrativa opcional para resolução.
- Administrador não abre chamados nem altera o conteúdo original.
- Cadastro público exclusivamente de funcionários.
- Normalização de e-mail antes de cadastro e autenticação.
- Modelo relacional composto por users e tickets.
- Interface institucional, responsiva e simples.

Preserve os limites de entrada definidos no PRD. Caso estejam ausentes, proponha limites proporcionais aos campos e registre a decisão.

Registre a aprovação das decisões e atualize a situação da Fase 01, sem reescrever os documentos desnecessariamente.

## 4. Objetivo

Implementar integralmente o MVP, executando as tarefas B01 a B06 do backlog existente.

Trabalhe em incrementos verificáveis, mas execute-os autonomamente dentro desta fase.

Não aguarde aprovação humana entre tarefas, exceto quando encontrar bloqueadores, contradições relevantes ou necessidade de alterar o escopo.

## 5. B01 — Banco de dados e dados fictícios

Implemente:

- database/schema.sql.
- database/seed.php.
- Tabelas users e tickets.
- Relacionamento 1:N.
- Chaves primárias e estrangeiras.
- Restrições de integridade.
- E-mail único.
- Perfil funcionário como padrão.
- Status pendente como padrão.
- Categorias e prioridades válidas.
- Campos de criação e atualização.

Crie os usuários fictícios exigidos pelo professor:

- Carlos — funcionário.
- Mariana — funcionária.
- Roberto — administrador.

Carlos e Mariana devem possuir chamados distintos, contemplando os três estados de atendimento.

Utilize password_hash() na inicialização dos usuários.

As credenciais demonstrativas devem ser exclusivamente fictícias e não reutilizadas de outras aplicações.

O script de inicialização deve ser reproduzível e evitar duplicação de registros.

Como o volume MySQL já existe, não presuma que o schema.sql será executado novamente pelo mecanismo de inicialização do Docker.

Aplique a estrutura ao banco existente de maneira não destrutiva.

Não remova volumes nem apague dados existentes automaticamente.

Verifique as tabelas, restrições, usuários e chamados antes de prosseguir.

## 6. B02 — Controles compartilhados de segurança

Implemente mecanismos reutilizáveis e simples para:

- Conexão PDO com consultas parametrizadas.
- Inicialização segura das sessões.
- Identificação do usuário autenticado.
- Verificação de perfil.
- Verificação de propriedade dos chamados.
- Verificação das permissões conforme o status.
- Geração e validação de tokens CSRF.
- Escape de conteúdo HTML.
- Validação de entrada.
- Mensagens de feedback.
- Tratamento de erros HTTP.

Centralize os controles quando isso evitar duplicação.

Não crie camadas, classes abstratas ou frameworks internos desnecessários.

Garanta cobertura dos requisitos RS01–RS10.

Nenhuma operação deve depender exclusivamente de verificações JavaScript ou de botões ocultos.

## 7. B03 — Cadastro, login e logout

Implemente:

- Página de cadastro.
- Nome, e-mail, senha e confirmação.
- Validação obrigatória no servidor.
- Verificação de duplicidade.
- Normalização de e-mail.
- Armazenamento seguro de senhas.
- Cadastro público sempre como funcionário.
- Página de login.
- Validação com password_verify().
- Regeneração do identificador de sessão após autenticação.
- Redirecionamento conforme o perfil.
- Logout por POST protegido por CSRF.
- Invalidação da sessão e do cookie correspondente.
- Proteção de páginas privadas.

Utilize mensagens de erro que não exponham informações sensíveis.

Verifique os fluxos válidos e inválidos antes de prosseguir.

## 8. B04 — Chamados do funcionário

Implemente:

- Abertura de chamados.
- Listagem dos próprios chamados.
- Consulta dos detalhes.
- Edição dos próprios chamados pendentes.
- Exclusão dos próprios chamados pendentes mediante confirmação.
- Consulta de status e resposta administrativa.

Campos editáveis pelo funcionário:

- Título.
- Descrição.
- Categoria.
- Prioridade.

O servidor deverá definir automaticamente:

- Proprietário.
- Status inicial.
- Datas.
- Resposta administrativa inicialmente ausente.

Não permita que requisições manipuladas modifiquem proprietário, perfil, status ou resposta administrativa.

Verifique a propriedade e o status em todas as operações aplicáveis, inclusive nas alterações realizadas diretamente por requisições HTTP.

As operações de alteração e exclusão devem verificar as permissões também no momento da gravação, evitando alterações indevidas quando o status mudar entre a consulta e a operação.

Não execute exclusões por GET.

## 9. B05 — Atendimento administrativo

Implemente:

- Listagem de todos os chamados.
- Identificação dos autores.
- Consulta de detalhes.
- Alteração de status.
- Registro e edição da resposta administrativa.
- Exclusão de qualquer chamado mediante confirmação.

Valide as transições de status no servidor.

Não permita que o administrador altere o título, descrição, categoria, prioridade ou proprietário do chamado.

Não permita acesso às operações administrativas por funcionários.

## 10. B06 — Dashboard e menu dinâmico

Implemente dashboards com indicadores calculados a partir do banco de dados:

- Chamados pendentes.
- Chamados em atendimento.
- Chamados resolvidos.

Funcionários visualizam exclusivamente seus registros e indicadores.

Administradores visualizam todos os registros e indicadores globais.

Implemente o menu dinâmico conforme o perfil autenticado, utilizando componentes compartilhados.

Substitua a página temporária da Fase 00 pela entrada definitiva da aplicação.

Utilize Bootstrap 5, HTML semântico, CSS e JavaScript nativo.

Priorize:

- Layout institucional.
- Sidebar responsiva.
- Formulários claros.
- Tabelas responsivas.
- Identificação textual e visual de status e prioridades.
- Estados vazios.
- Mensagens de erro e sucesso.
- Confirmações para operações destrutivas.
- Acessibilidade básica.
- Navegação por teclado.

Não implemente animações, gráficos complexos ou elementos decorativos desnecessários.

Não utilize informações estáticas para simular funcionalidades que deveriam consultar o banco.

A revisão visual aprofundada com Impeccable ficará para a Fase 03.

## 11. Validação incremental

Durante a implementação, realize verificações direcionadas para cada incremento:

- Sintaxe dos arquivos PHP criados ou modificados.
- Persistência e integridade dos dados.
- Cadastro e autenticação.
- CRUD.
- Restrições de acesso.
- Transições de status.
- Dashboard e menu por perfil.

Execute verificações mínimas de segurança durante o desenvolvimento.

A auditoria completa dos doze testes obrigatórios será realizada na Fase 03.

Utilize ferramentas existentes e, quando conveniente, scripts HTTP simples em Python.

Não instale frameworks de testes complexos sem necessidade.

Registre os testes executados e seus resultados reais em TESTES.md.

Não declare aprovação de testes que ainda não foram executados.

## 12. Documentação

Atualize somente o necessário:

- PLANEJAMENTO.md: situação das tarefas B01–B06.
- README.md: execução, inicialização do banco e contas demonstrativas.
- SEGURANCA.md: controles efetivamente implementados.
- TESTES.md: resultados e evidências.
- PROMPTS.md: registro desta execução e sugestões relevantes da IA.
- docs/DECISOES.md: novas decisões justificadas.
- docs/RASTREABILIDADE.md: correspondência com a implementação.

Atualize o PRD apenas se houver alteração autorizada de requisito.

Não duplique informações entre documentos.

## 13. Restrições

- Preserve a porta 8082.
- Preserve a infraestrutura validada.
- Preserve as credenciais existentes.
- Não exponha o MySQL ao host.
- Não apague volumes.
- Não exponha arquivos privados.
- Não reinstale dependências sem necessidade.
- Não recrie as skills.
- Não adicione frameworks de aplicação.
- Não implemente funcionalidades adicionais fora do MVP.
- Não execute testes contra sistemas externos.
- Não realize commit ou push automaticamente.
- Não inicie a Fase 03.

## 14. Economia de tokens e recursos

- Faça buscas direcionadas.
- Consulte apenas os arquivos pertinentes.
- Reaproveite análises e resultados anteriores.
- Evite releituras completas desnecessárias.
- Evite testes redundantes.
- Limite logs e saídas.
- Não reconstrua containers se as alterações não exigirem reconstrução.
- Evite refatorações sem benefício concreto.
- Utilize componentes compartilhados sem excesso de abstração.
- Não gere documentação extensa para decisões triviais.
- Encerre ao atingir os critérios de aceitação.
- Não comprometa segurança ou qualidade para economizar tokens.

## 15. Critérios de conclusão

A Fase 02 estará concluída quando:

- B01–B06 estiverem implementados.
- RF01–RF05 estiverem funcionalmente atendidos.
- Os controles RS01–RS10 estiverem implementados, ainda sujeitos à auditoria final.
- Banco e dados fictícios estiverem disponíveis.
- Cadastro, login e logout funcionarem.
- Funcionários acessarem somente seus próprios chamados.
- Funcionários editarem e excluírem somente chamados próprios pendentes.
- Administradores realizarem as operações permitidas.
- Transições de status forem validadas.
- Dashboards utilizarem dados reais e respeitarem permissões.
- Menu dinâmico estiver funcional.
- Interface estiver utilizável e responsiva.
- Verificações incrementais estiverem registradas.
- Aplicação estiver disponível em http://localhost:8082.

## 16. Relatório final

Apresente um relatório conciso contendo:

1. Situação das tarefas B01–B06.
2. Cobertura dos requisitos RF01–RF05 e RS01–RS10.
3. Arquivos relevantes criados ou modificados.
4. Testes executados e resultados.
5. Instruções para acessar a aplicação e localizar as credenciais demonstrativas.
6. Decisões ou alterações relevantes.
7. Falhas, limitações e pendências.
8. Sugestão de commit.

Registre a Fase 02 como concluída somente se os critérios forem efetivamente atendidos.

Encerre sem iniciar a auditoria final.

> Documento histórico sanitizado para publicação na REV02: somente referências pessoais de ambiente foram substituídas; objetivos, requisitos, decisões e resultados técnicos foram preservados.
