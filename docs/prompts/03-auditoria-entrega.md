
# Fase 03 — Auditoria, revisão visual e entrega final do HelpDesk

## 1. Contexto

Estado atual:

- Fase 00 — infraestrutura concluída.
- REV01 — simplificação arquitetural concluída.
- Fase 01 — planejamento concluído.
- Fase 02 — implementação concluída.
- Fase 03 — auditoria e entrega.

Ambiente:

- Projeto: `<diretorio-do-projeto>`.
- Aplicação: http://localhost:8082.
- Docker, Apache, PHP, MySQL, PDO e Bootstrap 5.
- Dois containers saudáveis.
- B01–B06 implementadas.
- RF01–RF05 funcionalmente atendidos.
- RS01–RS10 implementados, sujeitos à auditoria final.
- Três usuários fictícios e seis chamados iniciais.
- Seed validado sem duplicação.
- 19 arquivos PHP com sintaxe previamente validada.
- Verificações incrementais HTTP/PDO aprovadas.

Contas demonstrativas:

- carlos@example.test — funcionário.
- mariana@example.test — funcionária.
- roberto@example.test — administrador.

As senhas demonstrativas estão no arquivo local `.env.demo.json`, protegido por HTTP e ignorado pelo Git.

Não recrie a infraestrutura nem reinicie o desenvolvimento.

## 2. Objetivo

Concluir B07, realizando:

1. Auditoria de segurança.
2. Correção de falhas concretas.
3. Validação funcional final.
4. Revisão visual em navegador e com Impeccable.
5. Consolidação da documentação acadêmica.
6. Preparação do repositório para entrega.

Trata-se de um MVP acadêmico. Evite transformar esta etapa em uma auditoria empresarial extensa.

## 3. Fontes

Consulte:

- AF.pdf em docs/source/.
- AGENTS.md.
- PLANEJAMENTO.md.
- docs/PRD.md.
- docs/ARQUITETURA.md.
- docs/RASTREABILIDADE.md.
- SEGURANCA.md.
- TESTES.md.
- PRODUCT.md.
- DESIGN.md.
- Skills existentes.

Reaproveite os resultados das fases anteriores.

O AF.pdf é a fonte principal dos critérios obrigatórios de avaliação.

## 4. Auditoria estática de segurança

Atue como auditor de segurança de aplicações web.

Analise exclusivamente o código local do HelpDesk.

Verifique:

- RS01 — armazenamento e verificação de senhas.
- RS02 — proteção de páginas privadas.
- RS03 — autorização por perfil.
- RS04 — prevenção de SQL Injection.
- RS05 — prevenção de XSS.
- RS06 — prevenção de IDOR.
- RS07 — proteção CSRF.
- RS08 — segurança das sessões.
- RS09 — validação no servidor.
- RS10 — prevenção de escalonamento de privilégios.

Verifique especialmente:

- Rotas administrativas acessadas diretamente.
- Manipulação de parâmetros e identificadores.
- Manipulação de campos não editáveis.
- Permissões verificadas no momento da gravação.
- Transições inválidas de status.
- Exposição de informações sensíveis.
- Operações destrutivas por GET.
- Invalidação da sessão após logout.
- Uso de prepared statements.
- Escape de conteúdo fornecido por usuários.

Para cada problema encontrado, registre:

- Identificador.
- Arquivo e linha.
- Requisito afetado.
- Gravidade.
- Descrição.
- Evidência.
- Correção proposta.

Não invente vulnerabilidades para preencher a documentação.

Conclua o diagnóstico antes de modificar o código.

## 5. Auditoria dinâmica obrigatória

Execute os 12 testes definidos pelo professor, exclusivamente na aplicação local:

| ID   | Teste                          | Resultado esperado                                        |
| ---- | ------------------------------ | --------------------------------------------------------- |
| TS01 | Acesso sem autenticação      | Página privada bloqueada                                 |
| TS02 | Credenciais inválidas         | Autenticação recusada                                   |
| TS03 | Armazenamento de senhas        | Nenhuma senha em texto puro                               |
| TS04 | IDOR                           | Carlos não acessa chamados de Mariana                    |
| TS05 | Escalonamento de privilégios  | Cadastro manipulado continua criando funcionário         |
| TS06 | Acesso administrativo indevido | Funcionário não acessa operações administrativas      |
| TS07 | Manipulação de status        | Funcionário não altera status                           |
| TS08 | SQL Injection                  | Entradas não alteram a estrutura das consultas           |
| TS09 | XSS                            | Conteúdo inserido não executa JavaScript                |
| TS10 | CSRF                           | Operações sem token válido são rejeitadas             |
| TS11 | Restrição de edição        | Funcionário não edita nem exclui chamado em atendimento |
| TS12 | Encerramento de sessão        | Página privada exige nova autenticação após logout    |

Utilize dados fictícios e as contas demonstrativas existentes.

Para IDOR, CSRF, autorização e manipulação de status, teste diretamente as requisições HTTP, não apenas a visibilidade dos botões.

Verifique também se as operações rejeitadas não modificaram o banco.

Para XSS, diferencie a inspeção estática do escape de saída da verificação efetiva de execução no navegador.

Utilize os scripts de testes existentes. Complemente-os apenas quando necessário.

Não exponha senhas, cookies de sessão, tokens CSRF ou credenciais nos relatórios.

Registre cada teste como:

- Aprovado.
- Reprovado.
- Não testado.

Inclua resultado esperado, resultado observado e evidência reproduzível.

## 6. Correção das vulnerabilidades

Após o diagnóstico:

- Corrija falhas concretas relacionadas aos requisitos obrigatórios.
- Preserve a arquitetura simplificada.
- Priorize problemas de autenticação, autorização e integridade dos dados.
- Evite refatorações gerais.
- Execute novamente os testes afetados.
- Registre a situação antes e depois da correção.

Correções locais, pequenas e diretamente relacionadas aos requisitos aprovados estão autorizadas.

Solicite aprovação humana caso seja necessária alteração estrutural, mudança de requisito ou operação destrutiva.

Não considere uma vulnerabilidade corrigida apenas porque o código foi modificado. Verifique o comportamento.

Se nenhuma vulnerabilidade for encontrada, registre essa conclusão com os limites da auditoria realizada.

## 7. Validação funcional

Reaproveite os resultados incrementais da Fase 02.

Realize uma verificação final integrada dos fluxos principais:

### Funcionário

- Cadastro.
- Login.
- Abertura de chamado.
- Consulta de chamados próprios.
- Edição de chamado pendente.
- Exclusão de chamado pendente.
- Consulta de status e resposta administrativa.
- Indicadores do dashboard.
- Logout.

### Administrador

- Login.
- Consulta global.
- Identificação dos autores.
- Alteração de status.
- Registro de resposta.
- Exclusão de chamado.
- Indicadores globais.
- Logout.

Verifique:

- Duplicidade de e-mail.
- Campos obrigatórios.
- Categorias e prioridades inválidas.
- Identificadores inexistentes.
- Transições inválidas.
- Preservação dos dados após erros.
- Persistência após recarregar a página.

Não repita todas as verificações incrementais quando os resultados existentes e a ausência de alterações forem suficientes.

Utilize registros temporários identificáveis para os testes e remova somente os registros criados por eles.

Preserve os usuários e chamados demonstrativos originais.

## 8. Revisão visual com Impeccable

Consulte os materiais anteriores da disciplina e os arquivos PRODUCT.md e DESIGN.md.

Se Impeccable estiver disponível, utilize os comandos apropriados para:

- Auditoria técnica e visual.
- Análise crítica da interface.
- Responsividade.
- Acessibilidade.
- Consistência visual.
- Refinamento final.

Confirme os comandos disponíveis na instalação existente. Não invente comandos.

Não execute todos os comandos da ferramenta indiscriminadamente.

Priorize problemas concretos:

- Hierarquia visual.
- Contraste.
- Legibilidade.
- Espaçamento.
- Consistência dos formulários.
- Navegação por teclado.
- Menu responsivo.
- Tabelas em telas pequenas.
- Feedback de erros e sucesso.
- Estados vazios.
- Clareza das ações destrutivas.
- Identificação de status e prioridade.

Verifique pelo navegador, quando disponível:

- Login.
- Cadastro.
- Dashboard do funcionário.
- Formulário de chamado.
- Detalhes e edição.
- Dashboard administrativo.
- Atendimento administrativo.

Realize verificações em desktop e em viewport móvel.

Não redesenhe toda a aplicação.

Não introduza frameworks visuais adicionais.

Registre pelo menos uma recomendação de design aceita, modificada ou rejeitada, justificando a decisão.

Se Impeccable ou o navegador não estiverem disponíveis, registre a limitação. Não simule resultados.

## 9. Evidências

Organize evidências relevantes em docs/evidencias/.

Priorize:

- Dashboard do funcionário.
- Dashboard administrativo.
- Formulário de chamado.
- Atendimento administrativo.
- Interface móvel.
- Resultados dos testes obrigatórios.
- Correções de segurança relevantes.

Não produza dezenas de screenshots redundantes.

Não capture credenciais, tokens ou informações sensíveis.

## 10. Validação individual da aprendizagem

Preencha docs/VALIDACAO_INDIVIDUAL.md com as respostas às 15 perguntas do AF.pdf:

1. Diferença entre autenticação e autorização.
2. Por que senhas não devem ser armazenadas em texto puro.
3. Diferença entre hashing e criptografia.
4. Como o sistema identifica o usuário autenticado.
5. Em qual arquivo são verificadas as permissões.
6. Por que ocultar botões não impede operações indevidas.
7. O que acontece quando um funcionário altera o ID de um chamado.
8. Como prepared statements previnem SQL Injection.
9. Finalidade dos tokens CSRF.
10. Como a aplicação impede escalonamento de privilégios.
11. Por que validações no front-end são insuficientes.
12. Como o logout encerra a sessão.
13. Qual vulnerabilidade foi identificada durante a auditoria.
14. Qual decisão sugerida pela IA precisou ser revista.
15. Como demonstrar que o controle de acesso funciona.

As respostas devem ser concisas e baseadas na implementação real.

Identifique arquivos, funções e comportamentos concretos quando pertinente.

Na questão 13, não invente vulnerabilidades caso nenhuma tenha sido identificada.

Na questão 14, considere a simplificação arquitetural REV01 como possível evidência de revisão crítica de uma sugestão da IA.

Identifique as respostas como material de estudo sujeito à revisão do aluno.

## 11. Documentação final

Atualize apenas os documentos pertinentes.

README.md:

- descrição do projeto;
- identificação do aluno, se disponível;
- tecnologias;
- instruções reproduzíveis de instalação;
- configuração do ambiente;
- inicialização do banco;
- obtenção das credenciais demonstrativas;
- execução da aplicação;
- comandos de teste;
- funcionalidades e limitações.

PLANEJAMENTO.md:

- status das fases e tarefas;
- resultado da auditoria;
- pendências reais.

SEGURANCA.md:

- controles RS01–RS10;
- arquivos e funções responsáveis;
- justificativas;
- vulnerabilidades identificadas;
- correções;
- limitações.

TESTES.md:

- resultados anteriores preservados;
- 12 testes obrigatórios;
- resultados funcionais;
- evidências;
- total de aprovados, reprovados e não testados.

PROMPTS.md:

- histórico das quatro fases;
- revisão REV01;
- decisões aceitas, modificadas ou rejeitadas;
- registro da auditoria.

docs/DECISOES.md:

- decisões finais relevantes;
- justificativas;
- correções realizadas.

docs/RASTREABILIDADE.md:

- requisito;
- história;
- tarefa;
- implementação;
- teste;
- situação final.

PRODUCT.md e DESIGN.md:

- atualize somente se a revisão visual modificar decisões existentes.

Não duplique documentação.

## 12. Verificação dos entregáveis

Confirme a existência e consistência de:

- Código-fonte funcional.
- database/schema.sql.
- database/seed.php.
- README.md.
- PLANEJAMENTO.md.
- SEGURANCA.md.
- TESTES.md.
- PROMPTS.md.
- PRD.
- Arquitetura.
- Decisões técnicas.
- Rastreabilidade.
- Skills.
- PRODUCT.md.
- DESIGN.md.
- Respostas da validação individual.
- Evidências.
- Arquivos Docker.

Verifique que os arquivos protegidos não serão versionados, especialmente:

- .env.
- .env.local.
- .env.demo.json.
- Credenciais.
- Dumps.
- Logs sensíveis.
- Materiais privados.
- Arquivos contendo tokens ou sessões.

Inspecione o histórico Git existente.

O professor exige commits que demonstrem a evolução do projeto. Se não houver histórico de commits, registre essa pendência e proponha uma organização coerente com o estado real.

Não fabrique histórico retroativo nem altere datas artificialmente.

Não execute commit ou push sem autorização.

## 13. Restrições

- Preserve a porta 8082.
- Preserve a infraestrutura validada.
- Preserve os volumes e dados originais.
- Preserve as credenciais existentes.
- Não exponha o banco.
- Não implemente funcionalidades adicionais.
- Não altere requisitos aprovados.
- Não teste sistemas externos.
- Não instale dependências desnecessárias.
- Não publique a aplicação automaticamente.
- Não considere HTTPS validado se o ambiente utiliza apenas HTTP local.
- Não declare segurança absoluta.

## 14. Economia de tokens

- Faça buscas direcionadas.
- Reaproveite evidências e testes existentes.
- Evite releituras completas.
- Evite testes redundantes.
- Limite logs.
- Execute novamente apenas os testes afetados por correções, quando suficiente.
- Não reconstrua containers sem necessidade.
- Não produza documentação repetitiva.
- Não realize alterações estéticas sem benefício concreto.
- Encerre ao atingir os critérios de aceitação.
- Não comprometa segurança ou qualidade para economizar tokens.

## 15. Critérios de conclusão

A Fase 03 somente poderá ser considerada concluída quando:

- Os 12 testes obrigatórios estiverem executados e aprovados.
- RF01–RF05 estiverem funcionalmente verificados.
- RS01–RS10 possuírem evidências de implementação e validação.
- Não existirem vulnerabilidades conhecidas que comprometam os requisitos obrigatórios.
- Os fluxos principais estiverem funcionando.
- A revisão visual obrigatória planejada estiver realizada.
- A documentação refletir o sistema real.
- Os entregáveis estiverem disponíveis.
- Os dados originais estiverem preservados.
- As informações sensíveis estiverem protegidas.

Caso algum critério não possa ser atendido, identifique-o como pendente e explique o bloqueador.

A preparação técnica pode ser concluída independentemente do envio ao professor, mas não declare a entrega acadêmica realizada sem confirmação.

## 16. Relatório final

Apresente somente:

1. Situação final das quatro fases.
2. Resultado dos 12 testes obrigatórios.
3. Vulnerabilidades encontradas e corrigidas.
4. Resultado da validação funcional.
5. Melhorias visuais realizadas.
6. Documentos e evidências atualizados.
7. Limitações e pendências.
8. Instruções de execução.
9. Situação do Git e sugestão de commit.
10. Checklist dos entregáveis.

Encerre após concluir a auditoria e preparar a entrega.

> Documento histórico sanitizado para publicação na REV02: somente referências pessoais de ambiente foram substituídas; objetivos, requisitos, decisões e resultados técnicos foram preservados.
