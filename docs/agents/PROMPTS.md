# Prompts utilizados

## Fase 00 — inicialização

Fonte: `docs/prompts/00-inicializacao.md`. Execução solicitada pelo usuário nesta sessão. Objetivo: preparar infraestrutura local sem antecipar funcionalidades de negócio.

Resultados: Dockerfile, Compose, isolamento Apache, configuração PHP, PDO, página temporária, Composer PSR-4, proteções Git/Docker e documentação. Resultados de execução em TESTES.md.

Decisões técnicas propostas pela IA e aplicadas dentro desta fase: Bootstrap servido localmente; bind mount somente leitura e volume separado de autoload; `.env.local` porque o `.env` preexistente não é um dotenv válido; healthcheck HTTP que inclui a consulta PDO e healthcheck MySQL autenticado. Nenhuma dessas escolhas foi declarada aprovação humana de arquitetura futura.

Pendências humanas: revisão das decisões e evidências; aprovação do PRD e autorização da próxima fase; futuros commits para evidenciar evolução. Nenhum commit ou push executado.

## Migração organizacional — preparação da Fase 01

Solicitação: `docs/prompts/02-migracao.md` (referência histórica; arquivo ausente na árvore atual), execução autorizada pelo usuário. Objetivo: simplificar roadmap, arquitetura, documentação e skills, preservando a Fase 00.

Resultados: roadmap de quatro fases; instruções permanentes atualizadas; responsabilidades documentais definidas; inventário do escopo obrigatório; duas skills concisas; remoção apenas de sete diretórios com .gitkeep vazio. Não foram implementados banco, autenticação, CRUD ou dashboard. O arquivo 01-arquitetura.md foi preservado, sem executar automaticamente seu conteúdo.

Decisões da IA: manter Config/Database.php e autoload; eliminar reservas de camadas sem código; preservar as demais reservas úteis; manter o histórico da Fase 00 e usar links entre documentos. Justificativas em [docs/DECISOES.md](../DECISOES.md). Não houve instalação, reconstrução, commit ou push.

Pendências humanas: revisar as decisões, consolidar e aprovar o planejamento; autorizar a implementação somente no ponto de transição de fase. Resultados da validação desta migração são registrados em [TESTES.md](TESTES.md), sem transformar testes planejados em resultados aprovados.

## Fase 01 — planejamento consolidado

Fonte: [docs/prompts/01-planejamento.md](../prompts/01-planejamento.md), com orientação do usuário de considerar REV01 concluída, atuar incrementalmente nas pendências e preservar skills já validadas. Solicitação executada apenas como documentação, sem implementar código ou executar SQL.

Resultados: PRD ampliado sobre inventário existente; HU01–HU10 e aceitação; MoSCoW e limites do MVP; modelo users/tickets; contratos de páginas/acesso; backlog B01–B07 com dependências; matriz individual RF01–RF05/RS01–RS10; PRODUCT e DESIGN finalizados tecnicamente; controles de segurança e testes funcionais planejados. Fontes e evidências anteriores preservadas. Skills não modificadas nem revalidadas; infraestrutura não testada novamente.

Análise crítica: extras do contexto anterior não promovidos a requisitos obrigatórios; menu por perfil distinguido do AF.pdf; regras RN01–RN06, limites e modelo identificados como propostas, não aprovação humana. Detalhes em [docs/DECISOES.md](../DECISOES.md). Planejamento técnico concluído; aprovação humana pendente. Nenhuma implementação, instalação, commit ou push.

## Fase 02 — implementação incremental do MVP

Solicitação: executar [docs/prompts/02-implementacao.md](../prompts/02-implementacao.md). Autoriza B01–B06 e as decisões da seção 3, registradas em docs/DECISOES.md. Planejamento reaproveitado; skills aplicadas sem recriação/revalidação e requisitos não ampliados.

Resultados: schema/seed, sessão/autorização/CSRF/escape/validação compartilhados, cadastro/login/logout, operações de funcionário/administrador, painéis reais e menu responsivo. Verificações HTTP/PDO reproduzíveis em tests/Integration/smoke.py; resultados reais em TESTES.md. Interface usa HTML nativo para colapso/confirmação, sem dependências novas. Infraestrutura/porta 8082, credenciais, materiais e evidências anteriores preservados.

Análise crítica: a renderização inicial de erros não mudava HTTP para 422 a tempo; corrigida e retestada. O seed não foi presumido automático em volume existente: aplicado explicitamente após confirmar banco vazio. Senhas fictícias ficam somente em arquivo ignorado e stdin. Fase 02 concluída; não iniciada a auditoria final/Impeccable. Nenhum commit ou push.

## Organização temática do histórico Git após a Fase 02

Solicitação do usuário: organizar o estado existente em quatro commits locais temáticos, após a conclusão das fases 00, 01, 02 e da revisão REV01. O repositório estava em main, sem commits e sem arquivos no index. Identidade Git configurada foi verificada, sem alteração.

Agrupamento: infraestrutura e estrutura mínima; requisitos/arquitetura/planejamento/skills; implementação funcional; verificações incrementais e documentação de execução/histórico. Os commits representam o estado atual organizado retrospectivamente por tema, não versões reconstruídas das fases. Conteúdos anteriores dizendo “nenhum commit executado” são registros históricos de cada etapa. Nenhuma data de commit foi modificada e nenhum código/infraestrutura foi alterado para simular evolução.

Foram inspecionados status, regras de exclusão, arquivos candidatos e correspondências com credenciais locais sem revelar valores. .env, .env.local, .env.demo.json, vendor e materiais privados permanecem fora do versionamento; .env.example é reproduzível e permitido. O prompt existente da Fase 03 integra somente o histórico de instruções planejadas: essa fase não foi executada. Testes da aplicação não repetidos; sem push ou configuração de remoto.

## Fase 03 — auditoria e entrega técnica

Solicitação: [docs/prompts/03-auditoria-entrega.md](../prompts/03-auditoria-entrega.md). Aplicadas as duas skills existentes, sem alteração/revalidação. Fontes e análises anteriores reaproveitadas. Diagnóstico estático primeiro, sem vulnerabilidade concreta nos controles obrigatórios identificada; testes TS01–TS12 aprovados, incluindo XSS real em Chromium e replay de cookie após logout.

Smoke existente reutilizado; audit.py complementa os casos obrigatórios e browser.py usa biblioteca padrão/Chromium já instalado, sem dependências novas. Nenhuma conta/chamado original alterado; evidências sanitizadas em docs/evidencias. Reflexão: navegador foi localizado no cache após busca no PATH; não se presumiu indisponibilidade definitiva. Impeccable realmente não disponível nas ferramentas/skills/comandos locais, registrado como pendência sem inventar comandos/resultados.

Sugestão de design aceita: não fragmentar palavras em colunas curtas; manter título com quebra e rolagem interna da tabela. Alternativa de esconder colunas rejeitada. Ajuste CSS pontual e reteste visual apenas dos cenários afetados; sem correção funcional de segurança por não haver falha concreta encontrada. Teste de teclado ajustado para enviar Enter completo, sem modificar lógica do produto.

Respostas de validação individual produzidas como material de estudo sujeito à revisão do aluno. Segurança/funcionalidade e revisão Chromium executadas; revisão específica Impeccable pendente. Nenhum commit/push/publicação ou entrega ao professor executado nesta fase.

## REV02 — privacidade e sanitização para publicação

Solicitação: executar [REV02-sanitizacao-publicacao.md](../prompts/historico/REV02-sanitizacao-publicacao.md). Revisão abrangeu arquivos atuais/ocultos e ignorados relevantes, prompts/skills, oito screenshots/metadados e todos os objetos/commits Git locais, sem enviar dados a serviços externos.

Quatro caminhos pessoais substituídos por `<diretorio-do-projeto>` nos prompts de planejamento, implementação, auditoria e REV01; notas registram sanitização sem alteração técnica. Originais preservados em backups locais privados/ignorados. Documentação pública genérica, README com instruções portáteis e identificação acadêmica reservada a documento local privado; gitignore/dockerignore reforçados. Reorganização paralela de sete documentos para docs/agents foi preservada, com links relativos corrigidos sem recriar arquivos na raiz.

Oito capturas verificadas visualmente: somente contas fictícias; PNGs sem EXIF/XMP/texto identificador, portanto nenhuma alteração dos pixels/metadados foi necessária. Resultados acadêmicos e arquivos funcionais permaneceram inalterados; não repetidos testes de aplicação. Credenciais locais ignoradas, sem correspondência com conteúdo publicável/histórico inspecionado.

Pendência impeditiva de publicação: identidade pessoal em autor/committer dos quatro commits e identidade Git configurada; quatro caminhos ainda presentes no commit histórico final. Não foram reescritos commits, datas, refs ou reflogs. Plano de tratamento e necessidade de autorização específica em [DECISOES.md](../DECISOES.md). Nenhum commit/push/publicação; revisão não indica rotação de credenciais, pois não foram identificadas credenciais reais expostas.

## Autorização posterior — sanitização do histórico e envio

Após a REV02, o desenvolvedor autorizou explicitamente sanitizar os caminhos dos commits anteriores e, em seguida, commitar/enviar ao remoto configurado. Identidade pública com e-mail noreply já estava configurada e foi preservada, sem inventar valores. O remoto foi consultado antes do envio e não possuía branches/tags; não é necessário force push.

Backup privado do Git anterior preservado. Regravação substituiu somente quatro caminhos pessoais nos commits que os continham; mensagens, autor/committer, datas e versões técnicas mantidos. Três primeiros commits conservaram os hashes; os dois seguintes mudaram por árvore/pai sanitizados. Nenhuma limpeza destrutiva de objetos/reflogs; objetos originais locais não integram a referência publicada.

O commit final reúne as alterações já existentes da auditoria, sanitização e reorganização documental. AGENTS.md e demais artefatos Codex permanecem locais/ignorados conforme solicitação posterior; links públicos não dependem dessas instruções opcionais. Nenhum resultado de teste foi fabricado ou reexecutado por causa da operação Git.
