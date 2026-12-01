# Testes — Fase 00

Execução local em 30/11/2026. Resultados efetivamente observados, sem teste de funcionalidades futuras.

| Procedimento | Resultado observado |
|---|---|
| `docker compose --env-file .env.local config --quiet` | Aprovado; sintaxe e interpolação válidas |
| Build PHP/Apache | Concluído; PHP 8.4.28, Composer copiado da imagem oficial |
| Inicialização com `up -d --build --wait` | Após correções locais, helpdesk-app e helpdesk-db saudáveis |
| Extensões PHP | pdo, pdo_mysql e mbstring carregadas |
| PDO e charset | SELECT 1 retornou 1; charset do servidor utf8mb4 |
| Ausência de modelagem antecipada | 0 tabelas no schema da aplicação |
| `apache2ctl -t` | Syntax OK |
| Sintaxe PHP de index e Database | Sem erros |
| Composer validate --strict | composer.json válido |
| Composer dump-autoload --optimize | Sucesso; 2 classes no autoload, incluindo a classe interna Composer |
| Página / | HTTP 200 e mensagem de conexão PDO confirmada |
| CSS Bootstrap local | HTTP 200; CSS e licença presentes |
| /.env, /.env.local, /.git/config | HTTP 403 |
| /src/Config/Database.php, /database/schema.sql, /docs/source/AF.pdf | HTTP 404 |
| /skills/helpdesk/SKILL.md, /tests/, /composer.json | HTTP 404 |
| /assets/ | HTTP 403, sem listagem |
| Cabeçalhos HTTP | CSP restrita a self, nosniff e Cache-Control no-store presentes |
| Falha real do banco | Banco HelpDesk parado temporariamente; HTTP 503, mensagem genérica, sem SQLSTATE, stack trace ou classe de exceção no HTML |
| Exposição do MySQL | HostConfig.PortBindings vazio; portas 3306/33060 apenas internas |
| Persistência | Volume Docker em /var/lib/mysql; parada/retomada sem remoção do volume |
| Git | .env, .env.local, vendor e AF.pdf ignorados; .env.example permitido; nenhum segredo rastreado e index não alterado |
| Conteúdo da imagem | .env, .env.local, .git, docs, tests e skills ausentes |
| Configuração PHP | display_errors Off; strict_mode, only_cookies e httponly=1; SameSite=Lax |

## Problemas encontrados e correções

- Acesso inicial ao socket Docker negado no sandbox; validação executada com permissão de acesso ao daemon.
- `.env` preexistente sem formato dotenv: preservado; `.env.local` alternativo gerado sem exibir senhas.
- Aspas do healthcheck YAML corrigidas antes da construção; Compose validado novamente.
- Ponto de montagem vendor ausente sob bind somente leitura: criado diretório local ignorado; README inclui `mkdir -p vendor`.
- Portas 8080 e 8081 ocupadas por serviços existentes: somente `.env.local` usa 8082; exemplo mantém padrão 8080. Outros serviços preservados.
- Download inicial do Bootstrap bloqueado pela rede restrita: repetido com acesso permitido; CSS e licença salvos localmente.

## Limites

Não foi executado navegador gráfico nem inspeção visual responsiva. Testes HTTP e inspeção do HTML não substituem essa revisão. Persistência foi confirmada pelo volume montado e reinício do banco, sem inserir dados de negócio; teste com registros pertence à fase de modelagem. Não há validação de publicação HTTPS, proxy, autenticação ou RS01–RS10 integrados. Nenhum commit/push executado. Não foram apagados volumes.

Comandos de reprodução e operação estão no README. Healthcheck HTTP inclui consulta PDO; falha no banco deve tornar o app não saudável após o intervalo/retries configurados. A observação temporizada dessa transição para unhealthy não foi feita, pois o teste validou diretamente o HTTP 503 e restaurou o banco.

## Migração organizacional — 30/11/2026

A bateria da Fase 00 acima permanece como evidência histórica, sem reexecução nesta migração. Nenhum arquivo executável, infraestrutura, dependência, segredo ou asset foi alterado. Não foram iniciados, parados, reconstruídos ou inspecionados containers nesta execução; o último estado saudável é o registrado na Fase 00, não uma nova observação.

Verificações desta migração: inventário de diretórios/imports/autoload; remoção limitada a sete pastas contendo apenas .gitkeep vazio; validação das duas skills pelo quick_validate.py; conferência dos links relativos dos documentos editados; comparação SHA-256 dos arquivos funcionais, infraestrutura, credenciais, dependências, fontes e prompts; preservação literal dos registros históricos em PROMPTS.md, docs/DECISOES.md e neste arquivo, além do conteúdo anterior de PLANEJAMENTO.md. Resultados finais registrados abaixo após execução.

### Casos obrigatórios reservados à Fase 03

Todos **não executados para o MVP**; não confundir os resultados HTTP de infraestrutura com aprovação de autenticação/autorização.

1. Acesso a página privada sem autenticação deve ser bloqueado.
2. Credenciais inválidas devem falhar.
3. Senhas não podem ser armazenadas em texto puro.
4. Acesso ao chamado de outro funcionário por ID deve ser negado.
5. Manipular o perfil no cadastro não deve promover o usuário.
6. Funcionário não pode acessar rota administrativa diretamente.
7. Funcionário não pode alterar status.
8. Entradas de SQL Injection devem ser tratadas como dados.
9. Conteúdo de XSS não deve executar no navegador.
10. Alteração sem token CSRF válido deve ser rejeitada.
11. Funcionário não pode editar/excluir chamado em atendimento.
12. Após logout, páginas privadas devem exigir nova autenticação.

Casos funcionais, consulta direta ao banco e revisão manual complementarão esse conjunto. A revisão com Impeccable e sua disponibilidade ficam para a Fase 03. Não foram instaladas ferramentas de teste.

Resultado da validação da migração: **aprovado** nas verificações documentais e de integridade acima; 31 arquivos protegidos idênticos, 48 links relativos válidos em 14 documentos, duas skills válidas e sete reservas vazias removidas. Consolidação e aprovação da Fase 01 permanecem pendentes.

## Planejamento de validação do MVP — Fase 01

Os itens numerados 1–12 acima passam a ser referenciados por S01–S12, respectivamente, preservando a ordem do AF.pdf. **Todos pendentes de execução**. A evidência futura registrará usuário/perfil fictício, requisição ou passo, HTTP esperado/obtido, estado do banco antes/depois e conclusão; nunca cookies/tokens/senhas reais. Carlos e Mariana devem possuir chamados diferentes. Nas negativas de alteração, verificar que o banco não mudou.

Precisões para a auditoria: S01 testa cada família de rotas privadas; S04 tenta leitura, edição e exclusão de registro alheio; S05 manipula o perfil no cadastro; S06 cobre rotas/ações administrativas; S07 envia status por conta de funcionário; S08 aplica entradas de SQL Injection a login, cadastro e operações com chamados; S09 cobre título, descrição e resposta na lista/detalhe; S10 testa token ausente e inválido em cada POST; S11 cobre edição/exclusão de próprio chamado em atendimento (e F04 também resolvido); S12 reutiliza cookie antigo após logout. S03 inspeciona somente se há hash, sem publicar hashes/senhas. As demais expectativas são as dos doze casos originais acima.

### Funcionais essenciais — todos pendentes

| ID | Procedimento e resultado esperado | Histórias |
|---|---|---|
| F01 | Criar schema/seed em base local controlada e autorizada; conferir tipos, FK rejeitando autor inexistente, UNIQUE e padrões; Roberto/Carlos/Mariana e chamados distintos nos três status. Reexecutar seed sem duplicação, reset ou alteração de senhas/dados existentes | HU10 |
| F02 | Cadastro válido cria funcionário com hash; duplicidade inclusive diferença de caixa, confirmação divergente e limites inválidos falham sem gravação; perfil injetado não promove. Login válido por perfil, inválido genérico, ID muda após login e cookie é invalidado no logout | HU01/HU02 |
| F03 | Criar chamado válido, conferir campos/data/autor/status no banco e detalhe; dados inválidos falham. Injetar autor/status/resposta não altera valores protegidos; listar como Carlos e Mariana não mistura registros | HU03/HU04 |
| F04 | Editar/excluir próprio pendente; tentar terceiros, IDs inválidos, próprios em atendimento/resolvidos; verificar negativas e banco intacto. Alteração de status concorrente antes de POST deve impedir edição/exclusão. Cancelar exclusão não grava | HU05 |
| F05 | Administrador consulta todos com autor, responde e edita resposta única em qualquer status, avança uma etapa por vez e exclui em qualquer status. Rejeitar saltos/retrocesso/reabertura/status inválido e ação do funcionário. Não mudar autor/conteúdo do funcionário | HU06–HU08 |
| F06 | Comparar três contagens do painel com consulta direta, próprias por funcionário e globais por administrador; repetir após criar, mudar status e excluir. Base sem registros mostra zero e estado vazio; falha de consulta não simula sucesso | HU09 |
| F07 | GET em ações de alteração retorna 405 e não grava; POST sem token ou com token inválido retorna 403; IDs malformados/ausentes, enum e entradas fora dos limites falham; sucesso usa 303 e recarga não duplica. Conferir erro genérico sem detalhes internos | HU01–HU08 |
| F08 | Navegador manual em 360px/768px/desktop, teclado, foco, labels, mensagens e contraste; sidebar/menu, tabelas e formulários utilizáveis; textos de prioridade/status visíveis sem depender de cor. Revisão Impeccable na Fase 03 quando disponível | HU01–HU09 |
| F09 | Visitante/funcionário/administrador recebem destino e menu corretos; rota direta sem acesso continua negada. Após substituir index.php, conferir HTTP do healthcheck e PDO em sucesso/falha, motivado pela alteração dessa página na Fase 02, sem repetir toda a bateria da Fase 00 | HU02/HU09 |

Verificações pontuais durante B01–B06; execução completa e correção/reteste em B07/Fase 03. Nenhuma ferramenta instalada ou container executado para este planejamento. Revisão documental pontual da Fase 01 será registrada ao final, sem aprovar os casos pendentes.

Conferência documental da Fase 01 executada: links relativos dos 11 documentos editados válidos após corrigir referências ao antigo prompt de migração ausente; todos os 15 RF/RS com história/tarefa/teste; HU01–HU10 e F01–F09 identificados; B01–B07 sem dependências circulares; arquivos fora do escopo documental idênticos por SHA-256, incluindo infraestrutura, código, credenciais, skills, materiais originais e prompts disponíveis. Não executados testes da aplicação nem validação das skills. Planejamento técnico concluído; aprovação humana e todos os testes do MVP permanecem pendentes.

## Fase 02 — verificações incrementais executadas

Execução local em 30/11/2026, restrita ao HelpDesk em 8082. B01–B06 implementadas; esta seção não substitui os doze testes finais S01–S12 nem declara início de B07. Evidências anteriores preservadas integralmente.

| Verificação executada | Resultado observado |
|---|---|
| Sintaxe dos 19 arquivos PHP implementados/modificados | Sem erros; seis arquivos afetados pela correção de validação checados novamente |
| Inspeção prévia do banco | Nenhuma tabela existente; schema aplicado explicitamente via PDO, sem DROP/remoção de volume |
| Seed executado duas vezes | Sem duplicação/reset; 3 usuários e 6 chamados, Carlos/Mariana com um chamado em cada status; Roberto administrador |
| Integridade do banco | FK rejeitou autor inexistente com erro MySQL 1452 dentro de transação revertida; perfil default funcionario e status default pendente; hash identificado como bcrypt sem exibir valores |
| Cadastro/autenticação | Cadastro válido com e-mail normalizado, duplicidade e confirmação divergente rejeitadas com 422; perfil injetado não promove; hash verificado; login errado rejeitado, login dos três perfis demonstrativos e conta de teste funcionou |
| Sessão e acesso | ID mudou no login; página privada sem sessão redirecionou; funcionário em admin retornou 403; administrador em abertura de funcionário retornou 403; após logout página privada redirecionou |
| Chamados do funcionário | Criação com autor/status/resposta injetados manteve valores do servidor; título inválido falhou; leitura própria, edição e no-op permitidos; Carlos/Mariana sem mistura de IDs; chamado alheio retornou 404 |
| Estado/concorrência | Após transição administrativa, POST de edição/exclusão preparado para chamado antes pendente foi negado; próprios em resolvido apenas consultáveis. Predicados SQL também condicionam propriedade/status na gravação; janela concorrente exata entre SELECT e UPDATE não foi forçada |
| Atendimento administrativo | Consulta, resposta única editável e sequência pendente→em_atendimento→resolvido funcionaram; salto/retrocesso rejeitados com 422; conteúdo original preservado |
| Exclusões | GET retornou 405; POST sem CSRF retornou 403; proprietário excluiu pendente e administrador excluiu resolvido com confirmação; detalhe posterior retornou 404 |
| Escape mínimo | Texto de teste contendo tags apareceu escapado em detalhe; sem renderização como HTML bruto. Não substitui auditoria XSS completa |
| Dashboard e menu | Contagens próprias/globais reais coerentes com registros do banco/listas; conta nova mostrou zeros/estado vazio; menu e destinos variaram por perfil |
| Entrada/healthcheck | Entrada redireciona por sessão e a requisição HTTP do healthcheck segue até login com sucesso; ambos containers running/healthy |
| Privacidade/portas | Novo .env.demo.json retornou 403 por HTTP e é ignorado pelo Git; app em 127.0.0.1:8082; MySQL sem HostConfig.PortBindings |
| Limpeza dos testes | Apenas conta/chamados criados pelo smoke foram removidos; base final 3 usuários/6 chamados do seed preservada |

Reprodução: `python3 tests/Integration/smoke.py`, com Python padrão e acesso ao Docker/rede local. O script não mostra senhas, tokens ou cookies. As verificações de schema/seed, sintaxe, FK e healthcheck acima foram comandos direcionados adicionais; não foi repetida a bateria completa da infraestrutura.

Falhas e correções: formulário inválido retornou inicialmente 200 por definição tardia de status, corrigido para 422 antes de HTML; script inicialmente esperava 200 na entrada que deve redirecionar, ajustado para 302. Smoke completo passou depois dessas correções. O primeiro acesso Docker expirou na revisão automática de permissão; nova tentativa curta foi liberada. Nenhuma alteração de serviço ou configuração foi necessária.

Limites: sem navegador gráfico disponível, não foi executada revisão renderizada em 360/768/desktop, teclado ou contraste. Responsividade implementada por CSS/HTML e revisão de estrutura; F08 aprofundado/Impeccable continuam pendentes. A falha real do banco não foi provocada novamente nesta fase; o contrato positivo do healthcheck foi verificado e o SELECT 1/retorno 503 genérico foram preservados no código. Tentativas de SQL Injection, replay de cookie antigo, toda a matriz de CSRF/rotas e demais casos completos S01–S12 continuam pendentes de B07. Os testes pontuais acima não autorizam marcar a auditoria como concluída.

Resultado: Fase 02 concluída funcionalmente nos incrementos B01–B06, sujeita à auditoria final e revisão visual da Fase 03. Sem rebuild, reinstalação, commit ou push.
