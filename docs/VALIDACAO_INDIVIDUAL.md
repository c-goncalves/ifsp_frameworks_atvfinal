# Validação individual — material de estudo

Respostas baseadas na implementação e nos testes locais. **Sujeitas à revisão e explicação pelo aluno**; não comprovam, por si só, aprendizagem individual. Identificação completa do aluno não foi informada.

1. **Autenticação e autorização:** autenticação confirma quem entra; autorização decide o que essa pessoa pode fazer. Login valida senha; require_user e get_ticket restringem perfil e registros.
2. **Senhas em texto puro:** expõem diretamente todas as credenciais se o banco vazar. Cadastro e seed usam password_hash; o banco mantém somente o hash.
3. **Hashing e criptografia:** hash é verificação de mão única, sem chave de decriptação; criptografia é reversível com chave. password_verify compara a senha com o hash sem recuperar a senha original.
4. **Identificação do usuário:** login grava apenas user_id na sessão do servidor. O cookie helpdesk_session referencia essa sessão. current_user, em src/Security/bootstrap.php, consulta id/nome/e-mail/perfil no banco a cada requisição, sem confiar em perfil enviado pelo cliente.
5. **Permissões:** require_user, em src/Security/bootstrap.php, verifica sessão/perfil; get_ticket, em src/Repositories/tickets.php, restringe autor e status. public/employee/edit.php e delete.php também exigem autor/status no WHERE da gravação; páginas admin exigem administrador.
6. **Botões ocultos:** uma pessoa pode montar a requisição HTTP diretamente. O teste TS06 tentou as rotas administrativas como funcionário e recebeu 403 sem alteração no banco.
7. **ID alterado na URL:** Carlos recebeu 404 ao tentar ler/editar/excluir chamado de Mariana (TS04); não houve exposição nem alteração. ID malformado retorna 422.
8. **Prepared statements:** valores são enviados separadamente da estrutura SQL, sem concatenação de entrada na consulta. As tentativas de TS08 não autenticaram e o texto SQL em título permaneceu literal.
9. **CSRF:** token aleatório vinculado à sessão prova que o formulário corresponde à sessão; o servidor valida com hash_equals antes de gravar. TS10 rejeitou nove operações sem token/com token inválido, sem alteração no banco.
10. **Escalonamento:** cadastro fixa funcionario no INSERT; ignora perfil fornecido por HTTP. Administrador só é inicializado pelo seed CLI. TS05 confirmou funcionário mesmo com perfil administrativo enviado.
11. **Front-end insuficiente:** atributos required e selects podem ser ignorados. ticket_values e validação de cadastro verificam dados no PHP; testes diretos rejeitaram campos vazios, enum inválido e limites.
12. **Logout:** public/auth/logout.php exige POST/CSRF, apaga dados, expira cookie e chama session_destroy. TS12 reutilizou o cookie anterior de funcionário/administrador e não obteve acesso privado.
13. **Falha encontrada na auditoria:** não foi identificada vulnerabilidade concreta nos controles obrigatórios dentro do escopo estático/dinâmico executado; os 12 casos passaram. Isso não demonstra segurança absoluta. A revisão visual identificou quebra de palavras na tabela, corrigida como legibilidade, não vulnerabilidade de segurança.
14. **Sugestão da IA revista:** REV01 simplificou a proposta anterior para um monólito PHP com funções/componentes compartilhados, sem impor Controllers/Services/Middleware/Validators como camadas. Preservou os requisitos e reduziu arquivos/abstrações sem função concreta. No refinamento final, manteve-se Bootstrap e rolagem interna da tabela em vez de remover colunas.
15. **Demonstrar controle de acesso:** entrar como Carlos/Mariana/Roberto, conferir listas e indicadores, tentar ID de terceiro e rotas administrativas por HTTP, comparar estado do banco antes/depois e fazer replay do cookie após logout. Reproduzir tests/Integration/audit.py e observar TS01/TS04/TS06/TS07/TS10/TS11/TS12 sem exibir tokens/cookies/senhas.

Evidências e limites em [TESTES.md](agents/TESTES.md); roteiro reproduzível em tests/Integration/audit.py. HTTPS público e uso de Impeccable não foram validados nesta execução.
