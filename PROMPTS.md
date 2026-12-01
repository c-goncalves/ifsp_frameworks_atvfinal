# Prompts utilizados

## Fase 00 — inicialização

Fonte: `docs/prompts/00-inicializacao.md`. Execução solicitada pelo usuário nesta sessão. Objetivo: preparar infraestrutura local sem antecipar funcionalidades de negócio.

Resultados: Dockerfile, Compose, isolamento Apache, configuração PHP, PDO, página temporária, Composer PSR-4, proteções Git/Docker e documentação. Resultados de execução em TESTES.md.

Decisões técnicas propostas pela IA e aplicadas dentro desta fase: Bootstrap servido localmente; bind mount somente leitura e volume separado de autoload; `.env.local` porque o `.env` preexistente não é um dotenv válido; healthcheck HTTP que inclui a consulta PDO e healthcheck MySQL autenticado. Nenhuma dessas escolhas foi declarada aprovação humana de arquitetura futura.

Pendências humanas: revisão das decisões e evidências; aprovação do PRD e autorização da próxima fase; futuros commits para evidenciar evolução. Nenhum commit ou push executado.

## Migração organizacional — preparação da Fase 01

Solicitação: `docs/prompts/02-migracao.md` (referência histórica; arquivo ausente na árvore atual), execução autorizada pelo usuário. Objetivo: simplificar roadmap, arquitetura, documentação e skills, preservando a Fase 00.

Resultados: roadmap de quatro fases; instruções permanentes atualizadas; responsabilidades documentais definidas; inventário do escopo obrigatório; duas skills concisas; remoção apenas de sete diretórios com .gitkeep vazio. Não foram implementados banco, autenticação, CRUD ou dashboard. O arquivo 01-arquitetura.md foi preservado, sem executar automaticamente seu conteúdo.

Decisões da IA: manter Config/Database.php e autoload; eliminar reservas de camadas sem código; preservar as demais reservas úteis; manter o histórico da Fase 00 e usar links entre documentos. Justificativas em [docs/DECISOES.md](docs/DECISOES.md). Não houve instalação, reconstrução, commit ou push.

Pendências humanas: revisar as decisões, consolidar e aprovar o planejamento; autorizar a implementação somente no ponto de transição de fase. Resultados da validação desta migração são registrados em [TESTES.md](TESTES.md), sem transformar testes planejados em resultados aprovados.

## Fase 01 — planejamento consolidado

Fonte: [docs/prompts/01-planejamento.md](docs/prompts/01-planejamento.md), com orientação do usuário de considerar REV01 concluída, atuar incrementalmente nas pendências e preservar skills já validadas. Solicitação executada apenas como documentação, sem implementar código ou executar SQL.

Resultados: PRD ampliado sobre inventário existente; HU01–HU10 e aceitação; MoSCoW e limites do MVP; modelo users/tickets; contratos de páginas/acesso; backlog B01–B07 com dependências; matriz individual RF01–RF05/RS01–RS10; PRODUCT e DESIGN finalizados tecnicamente; controles de segurança e testes funcionais planejados. Fontes e evidências anteriores preservadas. Skills não modificadas nem revalidadas; infraestrutura não testada novamente.

Análise crítica: extras do contexto anterior não promovidos a requisitos obrigatórios; menu por perfil distinguido do AF.pdf; regras RN01–RN06, limites e modelo identificados como propostas, não aprovação humana. Detalhes em [docs/DECISOES.md](docs/DECISOES.md). Planejamento técnico concluído; aprovação humana pendente. Nenhuma implementação, instalação, commit ou push.

## Fase 02 — implementação incremental do MVP

Solicitação: executar [docs/prompts/02-implementacao.md](docs/prompts/02-implementacao.md). Autoriza B01–B06 e as decisões da seção 3, registradas em docs/DECISOES.md. Planejamento reaproveitado; skills aplicadas sem recriação/revalidação e requisitos não ampliados.

Resultados: schema/seed, sessão/autorização/CSRF/escape/validação compartilhados, cadastro/login/logout, operações de funcionário/administrador, painéis reais e menu responsivo. Verificações HTTP/PDO reproduzíveis em tests/Integration/smoke.py; resultados reais em TESTES.md. Interface usa HTML nativo para colapso/confirmação, sem dependências novas. Infraestrutura/porta 8082, credenciais, materiais e evidências anteriores preservados.

Análise crítica: a renderização inicial de erros não mudava HTTP para 422 a tempo; corrigida e retestada. O seed não foi presumido automático em volume existente: aplicado explicitamente após confirmar banco vazio. Senhas fictícias ficam somente em arquivo ignorado e stdin. Fase 02 concluída; não iniciada a auditoria final/Impeccable. Nenhum commit ou push.

## Organização temática do histórico Git após a Fase 02

Solicitação do usuário: organizar o estado existente em quatro commits locais temáticos, após a conclusão das fases 00, 01, 02 e da revisão REV01. O repositório estava em main, sem commits e sem arquivos no index. Identidade Git configurada foi verificada, sem alteração.

Agrupamento: infraestrutura e estrutura mínima; requisitos/arquitetura/planejamento/skills; implementação funcional; verificações incrementais e documentação de execução/histórico. Os commits representam o estado atual organizado retrospectivamente por tema, não versões reconstruídas das fases. Conteúdos anteriores dizendo “nenhum commit executado” são registros históricos de cada etapa. Nenhuma data de commit foi modificada e nenhum código/infraestrutura foi alterado para simular evolução.

Foram inspecionados status, regras de exclusão, arquivos candidatos e correspondências com credenciais locais sem revelar valores. .env, .env.local, .env.demo.json, vendor e materiais privados permanecem fora do versionamento; .env.example é reproduzível e permitido. O prompt existente da Fase 03 integra somente o histórico de instruções planejadas: essa fase não foi executada. Testes da aplicação não repetidos; sem push ou configuração de remoto.
