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

## Fase 03 — auditoria final local

Execução em 30/11/2026, exclusivamente localhost:8082. TS01–TS12 correspondem aos antigos S01–S12 na mesma ordem do AF.pdf. Os estados pendentes nas seções anteriores são registros históricos; esta seção contém o resultado vigente.

Diagnóstico estático concluído antes de alterar código: nenhuma vulnerabilidade concreta identificada nos controles obrigatórios examinados. Relatório com arquivos/linhas em `docs/evidencias/auditoria-estatica.md` (evidência local não versionada). Nenhuma correção de segurança foi inventada ou necessária no escopo executado. Cobertura limitada aos casos abaixo, sem garantia de segurança absoluta.

| ID | Resultado esperado | Resultado observado | Situação |
|---|---|---|---|
| TS01 | Bloquear páginas privadas sem login | Rotas privadas de leitura/alteração bloqueadas sem sessão; banco intacto. | Aprovado |
| TS02 | Recusar credenciais inválidas | Senha incorreta recusada com HTTP 422; sem acesso privado. | Aprovado |
| TS03 | Não persistir senhas em texto puro | Hashes de todos os usuários reconhecidos; senhas fictícias verificadas sem expor valores. | Aprovado |
| TS04 | Impedir Carlos de acessar chamados de Mariana | Carlos recebeu 404 ao consultar/editar/excluir chamado temporário de Mariana; banco intacto. | Aprovado |
| TS05 | Cadastro público sempre funcionário | Cadastro com perfil manipulado persistiu funcionário e não acessou admin. | Aprovado |
| TS06 | Negar operações administrativas a funcionário | Todas as rotas administrativas recusaram funcionário com 403; banco intacto. | Aprovado |
| TS07 | Funcionário não altera status | Campos status/resposta/autor injetados na edição ignorados; rota de status negada. | Aprovado |
| TS08 | Entrada não muda estrutura SQL | Tentativas em login/ID/enum recusadas; texto SQL permaneceu literal, sem autenticar ou alterar estrutura. | Aprovado |
| TS09 | Conteúdo não executa JavaScript | Título/descrição/resposta com payload escapados; Chromium não executou marcador em listas, detalhe e edição. | Aprovado |
| TS10 | Rejeitar operações sem CSRF válido | Nove POST testados sem token e com token inválido; todos 403 e banco intacto. | Aprovado |
| TS11 | Impedir edição/exclusão em atendimento | Próprio chamado em atendimento não pode ser editado/excluído, inclusive via POST; banco intacto. | Aprovado |
| TS12 | Cookie antigo não reabre sessão após logout | Logout invalidou sessão; cookie antigo de funcionário/admin não reabre página privada. | Aprovado |

**Total obrigatório: 12 aprovados, 0 reprovados, 0 não testados.** Casos negados de IDOR/perfil/CSRF/edição verificaram fingerprint dos registros antes/depois, além do HTTP. Testes usaram Carlos, Mariana e Roberto existentes e registros temporários próprios; a limpeza restaurou os registros originais exatamente (3 usuários e 6 chamados nesta execução). Auto incrementos podem avançar por inserções de teste; registros originais e seus campos permaneceram idênticos.

Reprodução: `python3 -B tests/Integration/audit.py`. Reutiliza Client do smoke, biblioteca padrão e Chromium instalado em cache/CHROME_BIN; nenhum pacote foi instalado. A ausência de navegador em outra máquina deve marcar TS09 como Não testado, mesmo com escape HTTP correto. JSON sanitizado em `docs/evidencias/auditoria-resultados.json` (evidência local não versionada), sem senhas/cookies/tokens.

### Validação funcional e visual

- `python3 -B tests/Integration/smoke.py`: fluxo integrado passou novamente, incluindo cadastro/duplicidade, login/logout, CRUD, isolamento, transições/resposta, exclusão e painéis. Reler detalhe verificou persistência; exclusões limitaram-se aos registros gerados pelo teste.
- `python3 -B tests/Integration/audit.py --functional-extra`: campos obrigatórios, categoria/prioridade inválidas, ID inexistente/malformado e contagens por status comparadas diretamente ao banco; todos aprovados e erros sem persistência.
- Chromium for Testing já instalado: login, cadastro, painéis, criação, detalhe/edição e atendimento em 1366px e 360px; sem overflow horizontal da página, controles com labels, h1/main/nav, foco por Tab, menu abre/fecha por Enter e estado vazio. Capturas desktop/mobile de painéis/formulário/atendimento geradas sem campos secretos visíveis; inspecionadas visualmente amostras desktop/mobile.
- Achado visual V01: overflow-wrap global quebrava palavras de cabeçalhos, autor e ação na tabela desktop. Correção pontual em public/assets/css/style.css: largura mínima de tabela, nowrap de colunas de dados/cabeçalhos, título com quebra permitida e rolagem dentro de table-responsive. Recomendação aceita: preservar todas as colunas e rolagem interna em móvel; rejeitada a alternativa de esconder dados essenciais para caber na tela.
- Reteste afetado: `python3 -B tests/Integration/audit.py --visual-only` passou sem repetir TS01–TS12. O teste de Enter inicialmente enviava sequência incompleta; ajuste no simulador produziu ativação nativa correta, sem alteração de lógica da aplicação.

**Impeccable não disponível:** sem comando no PATH, skill/instalação local nas fontes consultadas ou ferramenta conectada. O material da disciplina contém referência, mas não fornece uma instalação utilizável nesta sessão. Nenhum comando foi inventado e nenhuma ferramenta instalada. Revisão específica com Impeccable permanece Não testada; a revisão real em Chromium não foi atribuída ao Impeccable. Não foi feita certificação WCAG ou teste com leitor de tela. HTTPS público continua não validado.

### Preparação da entrega

Histórico Git existente: quatro commits temáticos reais, organizados após a Fase 02, sem datas retroativas; não comprova versões intermediárias de desenvolvimento. Não criado novo commit/push nesta fase. Evidências locais estão ignoradas por padrão; sumário sanitizado em docs/evidencias/README.md. Conferência dos entregáveis e proteção dos arquivos sensíveis registrada ao final desta execução. Identificação/revisão do aluno e envio ao professor permanecem pendentes.

Auditoria de segurança e validação funcional concluídas; B07 fica com limitação de revisão Impeccable, sem declarar integralmente cumprida a revisão com essa ferramenta indisponível.

Conferência final de integridade: infraestrutura, credenciais, skills e AF.pdf idênticos ao início. Sete fontes auxiliares de docs/source presentes no snapshot inicial estão ausentes ao final; não houve comando desta execução para removê-las e não foram recriadas. Preservação desses sete arquivos não pode ser confirmada; verificar a alteração externa antes de concluir essa obrigação. Segredos permanecem ignorados, .env.example rastreado, sem senhas locais nos candidatos. Entregáveis locais e oito capturas presentes; git diff --check sem erros, sem staging/novos commits.

## REV02 — verificações de privacidade e portabilidade

Sem reexecução de testes funcionais: PHP/SQL/JS/CSS e infraestrutura executável não foram modificados nesta revisão. Preservados os resultados anteriores e hashes de credenciais, materiais originais presentes, imagens e código. Mudanças limitadas a documentação, links e regras de exclusão; reorganização paralela de documentos preservada.

- Quatro caminhos pessoais removidos dos arquivos atuais; busca pós-sanitização sem correspondências de caminhos pessoais, identidade configurada ou senhas locais nos candidatos publicáveis.
- Oito imagens inspecionadas visualmente e por chunks PNG, sem dados/metadados pessoais encontrados; nenhuma imagem editada ou evidência falsificada. Relatórios textuais não armazenam cookies/tokens/senhas.
- Segredos locais, vendor, fonte privada, backups originais, IDE, caches, Zone.Identifier, HAR, sessões e arquivos compactados protegidos. .env.example permitido; nenhum arquivo ignorado já rastreado.
- Snapshot temporário dos arquivos atuais elegíveis, sem Git/segredos/vendor/fontes privadas: Dockerfile, Compose, Composer, entrypoint, conexão, controles, templates, schema/seed presentes. Verificação estática de portabilidade, **sem afirmar execução de um clone limpo** ou novo build.
- Links relativos conferidos para a organização atual em docs/agents; documentação pública não solicita inserir identificação pessoal no README.
- Quatro commits e 95 objetos auditados; identidade pessoal dos autores/committers e quatro caminhos no commit 481e14e permanecem. Uma branch, zero tags/stashes/remotos/objetos inacessíveis reportados. Nenhuma reescrita ou alteração de identidade realizada.

Relatório local sanitizado: `docs/evidencias/rev02-privacidade.json` (evidência local não versionada). Situações distintas: árvore atual revisada; histórico não sanitizado; publicação **pendente**. Rotação não indicada pelos achados de credenciais desta auditoria. A revisão de Impeccable e as demais pendências acadêmicas anteriores não foram simuladas ou encerradas pela sanitização.

## Conferência após autorização de sanitização e commit

Histórico main regravado somente para remover caminhos pessoais, mantendo mensagens/identidade pública e datas originais; backup Git privado preservado. Três primeiros commits inalterados; dois hashes posteriores substituídos. Worktree idêntico antes/depois da regravação, sem reset destrutivo ou limpeza de objetos. Remoto consultado vazio; envio normal autorizado.

Conferências finais limitadas a privacidade, links públicos, staging e metadados Git. Não repetir testes funcionais pela operação de commit; resultados anteriores permanecem válidos. AGENTS.md é instrução local ignorada e não requisito para executar o clone; links públicos não dependem desse arquivo. Objetos/backups originais só locais, sem envio de refs privadas.
