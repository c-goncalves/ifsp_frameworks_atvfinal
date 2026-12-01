# Rastreabilidade — planejamento consolidado

Matriz inicial preservada abaixo como registro da preparação; a matriz consolidada ao final é a referência vigente. Sem evidência de implementação de negócio. O [PRD](PRD.md) contém os requisitos; [PLANEJAMENTO.md](agents/PLANEJAMENTO.md) contém as tarefas de consolidação.

| Escopo | Tarefa de planejamento | Implementação | Validação prevista |
|---|---|---|---|
| RF01–RF05 | P01, P02, P03 | Fase 02 pendente | Fluxos funcionais, dados e permissões; detalhamento pendente |
| RS01–RS10 | P01, P02, P03 | Fase 02 pendente | Doze testes de segurança na Fase 03, com verificações pontuais antes |
| Menu dinâmico por perfil | P01, P04 | Fase 02 pendente | Menu para cada perfil e negativa de acesso direto |
| Histórias, aceitação, MVP e MoSCoW | P01 | Não se aplica | Revisão humana da Fase 01 |
| Modelagem relacional e rotas | P02 | Fase 02 pendente | Integridade e controle de acesso, detalhamento pendente |
| Skills e sistema visual | P04 | Skills básicas preparadas nesta migração; sistema visual pendente | Revisão contra PRD consolidado e futura revisão visual |
| Análise crítica, decisões e prompts | P05 | Registro contínuo | Revisão dos documentos, sem presumir aprovação humana |
| Validação individual | P05 | Respostas pendentes | Explicação baseada no sistema implementado |

A matriz consolidada a seguir vincula individualmente RF/RS às tarefas e aos casos de teste. Não marcar requisitos como aprovados com base em código gerado ou testes apenas planejados. Evidências reais de infraestrutura preservadas em [TESTES.md](agents/TESTES.md).

## Matriz consolidada vigente

Histórias e critérios no [PRD](PRD.md); tarefas Must no [backlog](agents/PLANEJAMENTO.md); testes em [TESTES.md](agents/TESTES.md). Cobertura significa planejamento, não implementação ou aprovação. Todos os testes de negócio estão pendentes.

| Requisito | Histórias | Tarefas | Testes previstos |
|---|---|---|---|
| RF01 | HU01/HU10 | B01/B03 | F01/F02, S03/S05 |
| RF02 | HU02 | B02/B03 | F02/F09, S01/S02/S12 |
| RF03 | HU03–HU08/HU10 | B01/B04/B05 | F01/F03/F04/F05, S04/S06 |
| RF04 | HU03/HU05/HU07/HU08 | B04/B05 | F03/F04/F05, S07/S11 |
| RF05 | HU09 | B06 | F06/F09 |
| RS01 | HU01/HU02/HU10 | B01/B03 | S02/S03, F01/F02 |
| RS02 | HU02–HU09 | B02–B06 | S01/S12, F09 |
| RS03 | HU02–HU09 | B02–B06 | S06/S07, F05/F09 |
| RS04 | HU01–HU10 | B01–B06 | S08, F01–F06 |
| RS05 | HU01/HU03–HU09 | B02–B06 | S09, F08 |
| RS06 | HU04/HU05 | B02/B04 | S04/S11, F04 |
| RS07 | HU01–HU03/HU05/HU07/HU08 | B02–B05 | S10, F07 |
| RS08 | HU02 | B02/B03 | S01/S12, F02 |
| RS09 | HU01–HU08/HU10 | B01–B05 | S07/S08, F01–F05/F07 |
| RS10 | HU01/HU10 | B01/B03 | S05, F01/F02 |
| Menu por perfil, requisito do planejamento | HU09 | B02/B06 | S06, F09 |
| Interface responsiva/acessível, requisito do planejamento | HU01–HU09 | B03–B06 | F08 |

B07 executa/reconcilia toda a matriz na Fase 03. HU10 cobre inicialização fictícia; as perguntas de aprendizagem permanecem em [VALIDACAO_INDIVIDUAL.md](VALIDACAO_INDIVIDUAL.md). Nenhum RF01–RF05 ou RS01–RS10 sem história, tarefa ou teste previsto identificado. Opcionais do PRD não entram como pendência obrigatória.

## Correspondência com o código — Fase 02

A matriz consolidada acima permanece como contrato de cobertura. B01–B06 implementadas; B07 pendente. Não confundir verificação incremental com aprovação final de S01–S12/F01–F09.

| Escopo | Implementação | Evidência incremental |
|---|---|---|
| RF01, RS01/RS09/RS10 | database/schema.sql e seed.php; public/auth/register.php | Seed duas vezes, UNIQUE, hash, perfil fixo e validação |
| RF02, RS02/RS03/RS07/RS08 | src/Security/bootstrap.php; public/auth/login.php e logout.php | Login válido/inválido, novo ID, logout, negativa de acesso e CSRF |
| RF03/RF04, RS04/RS05/RS06/RS09 | src/Repositories/tickets.php; public/employee/ e public/admin/ | CRUD, isolamento, texto escapado, resposta e sequência de status |
| RF05, menu e interface | public/employee/index.php, admin/index.php, public/index.php; templates/components/ui.php; public/assets/css/style.css | Contagens próprias/globais, menu, entrada e healthcheck HTTP; revisão visual pendente |

Reprodução: `tests/Integration/smoke.py`; resultados/limites em [TESTES.md](agents/TESTES.md). Nenhum requisito obrigatório sem implementação identificado; comprovação final de segurança e responsividade depende da Fase 03.

## Situação final local — Fase 03

TS01–TS12 usam os mesmos casos S01–S12 previstos na matriz consolidada. Histórias, tarefas e implementação dessa matriz permanecem válidas; estado vigente a seguir.

| Requisito | História / tarefa | Implementação | Validação / situação |
|---|---|---|---|
| RF01 | HU01/HU10; B01/B03/B07 | schema/seed; cadastro | Smoke + TS03/TS05; aprovado localmente |
| RF02 | HU02; B02/B03/B07 | bootstrap; login/logout | Smoke + TS01/TS02/TS12; aprovado |
| RF03 | HU03–HU08/HU10; B01/B04/B05/B07 | tickets.php; employee/admin | Smoke integrado, TS04/TS06, funcionais extras; aprovado |
| RF04 | HU03/HU05/HU07/HU08; B04/B05/B07 | SQL de edição/exclusão/status | Smoke + TS07/TS11; aprovado |
| RF05 | HU09; B06/B07 | dashboard_data e UI | Smoke + contagens por status conferidas no banco; aprovado |
| RS01 | HU01/HU02/HU10; B01/B03/B07 | password_hash/password_verify | TS02/TS03; aprovado |
| RS02 | HU02–HU09; B02–B07 | current_user/require_user | TS01/TS12; aprovado |
| RS03 | HU02–HU09; B02–B07 | require_user e ações admin | TS06/TS07; aprovado |
| RS04 | HU01–HU10; B01–B07 | PDO nativo e parâmetros | TS08; aprovado |
| RS05 | HU01/HU03–HU09; B02–B07 | e e UI compartilhada | TS09 em Chromium; aprovado |
| RS06 | HU04/HU05; B02/B04/B07 | get_ticket e predicados SQL | TS04/TS11; aprovado |
| RS07 | HU01–HU03/HU05/HU07/HU08; B02–B05/B07 | check_csrf e POST | TS10, nove operações; aprovado |
| RS08 | HU02; B02/B03/B07 | sessão/login/logout | Smoke + TS12, replay; aprovado |
| RS09 | HU01–HU08/HU10; B01–B05/B07 | validação compartilhada/formulários | TS07/TS08 e funcionais extras; aprovado |
| RS10 | HU01/HU10; B01/B03/B07 | perfil fixo e seed CLI | TS05; aprovado |
| Menu/design | HU01–HU09; B06/B07 | UI e style.css | Chromium 1366/360, Tab/Enter, labels e screenshots; aprovado no escopo local; Impeccable pendente |

Nenhum requisito obrigatório de segurança/funcionalidade sem cobertura identificada. B07: testes e revisão Chromium executados; limitação remanescente de Impeccable indisponível. Validação individual preenchida como material de estudo, sujeita à revisão do aluno; não presumir entrega acadêmica realizada.
