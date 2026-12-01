# Segurança — Fase 00

Implementado: Apache serve somente public/, nega raiz interna e dotfiles, desativa listagem e symlinks; cabeçalhos CSP, nosniff e no-referrer; erros PHP sem exibição pública; log de falha de conexão somente com classe da exceção; PDO utf8mb4, exceções e prepared statements nativos configurados; usuário MySQL da aplicação distinto de root; MySQL sem publicação de porta; app restrito a localhost; código de desenvolvimento somente leitura; segredos externos ao código e exclusões Git/Docker; Bootstrap local.

PHP configura strict mode, only cookies, HttpOnly e SameSite=Lax. Secure é desativado somente como padrão HTTP local e ativado pela página quando APP_URL é HTTPS ou APP_ENV=production. Isso não implementa autenticação e não substitui validação de proxy/HTTPS nem um bootstrap comum futuro de sessão. APP_DEBUG não expõe erros.

.env anterior preservado; .env.local gerado com senhas aleatórias, permissão 0600 e ignorado. Variáveis de ambiente ainda são acessíveis a administradores do Docker. Não há cofre de segredos ou isolamento contra administrador do host. Arquivos privados montados fora do DocumentRoot continuam legíveis pelo processo se o código PHP estiver comprometido; o bloqueio HTTP não elimina esse risco.

Pendente: RS01–RS10 como funcionalidades integradas (hash de senhas, autenticação, autorização, consultas de negócio parametrizadas, escape de conteúdo de usuários, IDOR, CSRF, ciclo de sessão, validação e proteção contra promoção de perfil), HTTPS público e auditoria de aplicação. Não há formulários, usuários, registros ou sessões autenticadas nesta fase. Nenhuma afirmação de segurança completa.

## Controles planejados — Fase 01

Estado: não implementados; a seção da Fase 00 acima permanece como evidência do que já existe. As histórias e regras ficam no [PRD](docs/PRD.md); testes em [TESTES.md](TESTES.md).

| ID | Controle e critério de implementação | Teste previsto |
|---|---|---|
| RS01 | password_hash/password_verify; VARCHAR(255); nunca persistir senha/confirmação; mensagem de login genérica | S02/S03, F02 |
| RS02 | Bootstrap comum valida sessão antes de saída/consulta privada; sem sessão redireciona e encerra processamento | S01/S12 |
| RS03 | Perfil da sessão definido no servidor; checagem administrativa em cada página e ação | S06/S07, F09 |
| RS04 | PDO nativo já configurado; todo valor de entrada em consulta parametrizada; nomes/enum por lista permitida | S08, F01–F06 |
| RS05 | Texto/atributos HTML escapados com UTF-8; sem interpolar conteúdo do usuário em script, estilo ou HTML bruto | S09 |
| RS06 | SELECT e gravações restritos por autor; UPDATE/DELETE incluem propriedade e status, não apenas checagem prévia | S04/S11, F04 |
| RS07 | Token aleatório de sessão validado com comparação segura antes de todo POST, incluindo cadastro/login/logout; GET nunca altera dados | S10, F07 |
| RS08 | Strict mode/cookies existentes integrados ao bootstrap, Secure para HTTPS/produção, regenerar ID no login; logout invalida dados e cookie; páginas privadas no-store | S01/S12, F02 |
| RS09 | Campos/limites do PRD, enums por lista permitida, inteiros positivos, duplicidade de e-mail tratada; transição valida estado anterior | F02–F05/F07, S07/S08 |
| RS10 | Ignorar perfil enviado pelo cadastro e fixar funcionário; sem rota HTTP para promoção; seed administrativo só CLI | S05, F01/F02 |

B02 prepara helpers e B03–B06 aplicam controles em cada fluxo. Método indevido retorna 405; CSRF/perfil/status proibidos não modificam banco. Detalhes de erros de banco não chegam ao HTML nem a logs com credenciais. Não adicionar autenticação empresarial, cofre ou novos serviços para o exercício. Publicação HTTPS continua fora do MVP local; a validação futura deve diferenciar HTTP local de produção sem relaxar a proteção de sessão.

## Implementação efetiva — Fase 02

A seção “Controles planejados” acima registra o estado anterior. RS01–RS10 agora estão implementados, ainda sujeitos à auditoria final:

- `src/Security/bootstrap.php`: sessão com strict mode, HttpOnly, SameSite=Lax e Secure conforme ambiente/URL; revalidação do usuário/perfil no banco por requisição; autorização, CSRF aleatório de sessão com hash_equals, métodos, validação, escape, flash e erros genéricos sem detalhes sensíveis.
- `public/auth/`: password_hash/password_verify, cadastro fixo funcionário, normalização e UNIQUE de e-mail, tratamento de duplicidade, regeneração do ID no login, logout POST com invalidação de sessão/cookie. Formulários públicos também validam CSRF.
- `src/Repositories/tickets.php` e páginas employee/admin: leitura por proprietário; UPDATE/DELETE de funcionário condicionados a id/user_id/status no SQL; administrador verificado no servidor; transição compara estado atual/anterior. Resposta/status/autor não são editáveis pelo funcionário e conteúdo original não é editável pelo administrador.
- Consultas de entrada usam parâmetros; UI escapa texto/atributos e preserva conteúdo como texto simples. Dashboard consulta o banco por perfil. Mensagens e status de erro definidos antes de renderizar; página privada no-store.
- `database/seed.php`: somente CLI, hashes e senhas fictícias via stdin, transação, sem duplicação/reset; `.env.demo.json` local 0600 ignorado e bloqueado por HTTP. FK, enums, e-mail UNIQUE e padrões no banco; UTC na conexão e apresentação São Paulo.

Verificações incrementais estão em TESTES.md. Não significam auditoria completa. Rate limit, recuperação de senha, expiração por inatividade, logs de auditoria e HTTPS público não foram adicionados; os opcionais permanecem fora do MVP. Bootstrap/infraestrutura e credenciais de banco não foram alterados. Não há cofre ou proteção contra administrador do Docker/host, conforme limitações anteriores.
