# Planejamento atual

| Fase | Objetivo | Status |
|---|---|---|
| 00 | Infraestrutura e configuração | Concluída |
| 01 | Planejamento consolidado | Concluído; execução/decisões autorizadas pelo envio da Fase 02 |
| 02 | Implementação incremental do MVP | Concluída; auditoria final pendente |
| 03 | Auditoria, validação e entrega | Testes e Chromium aprovados; Impeccable indisponível, encerramento integral pendente |

A migração e o planejamento técnico estão concluídos. A solicitação de execução de 02-implementacao.md autoriza B01–B06 e as decisões da seção 3; transição registrada em docs/DECISOES.md. REV01 concluída conforme informação do usuário, sem reabertura. As fases são pontos de validação humana; tarefas internas de uma fase autorizada não exigem prompts independentes. Fase 02 concluída; Fase 03 autorizada e executada conforme resultado vigente abaixo.

## Backlog da consolidação

| ID | Entrega | Prioridade | Dependência | Critério de conclusão | Status |
|---|---|---|---|---|---|
| P01 | PRD com histórias, aceitação, MVP e MoSCoW | Must | AF.pdf e escopo preservado | RF01–RF05, RS01–RS10 e menu por perfil cobertos; extras separados | Concluído; execução autorizada pelo envio da Fase 02 |
| P02 | Arquitetura, rotas e modelagem relacional | Must | P01 | Permissões, users/tickets 1:N, tipos e restrições justificados | Técnico concluído; REV01 preservada |
| P03 | Backlog técnico de implementação e rastreabilidade | Must | P01, P02 | Tarefas com dependências, critérios e testes por RF/RS | Técnico concluído |
| P04 | Skills e sistema visual | Must | P01 para revisão final | Duas skills concisas e padrões acessíveis alinhados ao PRD | Concluído; skills preservadas sem revalidação |
| P05 | Revisão crítica e validação humana | Must | P01–P04 | Decisões/prompt registrados; planejamento revisável e aprovação explícita | Concluído; autorização registrada ao iniciar Fase 02 |

O [PRD](../PRD.md) é o local dos requisitos, a [arquitetura](../ARQUITETURA.md) contém rotas/banco e a [rastreabilidade](../RASTREABILIDADE.md) vincula requisitos, tarefas e testes. Na Fase 02, implementar banco/dados fictícios → autenticação e autorização → menu → CRUD → dashboard, conforme o backlog abaixo após aprovação. Na Fase 03, executar os doze testes de segurança, testes funcionais, correções, revisão visual com Impeccable e documentação final. Não instalar ferramentas nesta migração.

## Backlog técnico de implementação — situação após Fase 02

Todas as prioridades são Must para completar o MVP; opcionais ficam fora deste backlog. Critérios detalhados nas histórias do [PRD](../PRD.md); casos em [TESTES.md](TESTES.md). Cada tarefa interna inclui verificações pontuais, sem exigir aprovação separada. B01–B06 implementadas e verificadas incrementalmente; B07 aguarda autorização da Fase 03.

| ID | Tarefa / vínculo | Dependências | Aceitação e verificação | Estado |
|---|---|---|---|---|
| B01 | Criar schema users/tickets e seed CLI fictício; RF01/RF03, HU10 | Aprovação humana Fase 01 | Modelo implementado, FK/UNIQUE/defaults corretos; seed sem duplicar/alterar base existente. F01, S03; inspeção direta do banco | Concluída; verificações em TESTES.md |
| B02 | Compartilhar sessão, acesso, CSRF, validação e escape; RS02–RS09, HU01–HU09 | B01 | Bootstrap antes da saída; cookies/ciclo de sessão, POST/CSRF, métodos e erros conforme PRD. Verificações pontuais S01/S06/S09/S10 e F07 | Concluída; verificações em TESTES.md |
| B03 | Cadastro, login e logout; RF01/RF02, RS01/RS08/RS10, HU01/HU02 | B02 | Cadastro fixo funcionário, hash, e-mail único, login por perfil, sessão regenerada/logout inválida. F02, S01–S03/S05/S08/S10/S12 | Concluída; verificações em TESTES.md |
| B04 | Lista/detalhe, criação, edição e exclusão de funcionário; RF03/RF04, HU03–HU05 | B03 | Autor/status do servidor e condições de propriedade/status na gravação; retorno seguro. F03/F04, S04/S07–S11 | Concluída; verificações em TESTES.md |
| B05 | Consulta global, transição, resposta e exclusão administrativa; RF03/RF04, HU06–HU08 | B03, B04 | Autor visível; fluxo sequencial e resposta única; sem edição de conteúdo/proprietário. F05, S06–S10 | Concluída; verificações em TESTES.md |
| B06 | Painéis reais e menu responsivo; RF05/menu, HU09 | B04, B05 | Contagens próprias/globais e navegação por perfil; acessibilidade/estados definidos no DESIGN. Preservar HTTP/PDO do healthcheck e porta 8082. F06/F08/F09 | Concluída; verificações em TESTES.md |
| B07 | Auditoria, correções e entrega; todos RF/RS | B06 e autorização Fase 03 | Executar S01–S12/F01–F09, registrar falhas/correções/reteste; revisar visual com Impeccable quando disponível, concluir docs e validação individual | TS01–TS12 e funcional aprovados; revisão Chromium feita; pendência Impeccable |

RS04/RS05/RS07/RS09 são transversais: cada incremento que receba entrada, consulte ou altere dados deve aplicá-los. B02 prepara mecanismos; B03–B06 integram e verificam. B07 não adia segurança para o final. As dependências só apontam a tarefas anteriores, sem ciclos.

## Registro de encerramento técnico da Fase 01 — anterior à autorização

Registro ao encerrar Fase 01: P01–P04 tecnicamente concluídos; P05 aguardava decisão humana. A execução posterior da Fase 02 autorizou as decisões previstas no prompt. RF01–RF05 e RS01–RS10 possuem história, tarefa e teste previstos em [rastreabilidade](../RASTREABILIDADE.md); nenhum requisito obrigatório sem cobertura documental identificado. Isso não representa validação funcional nem execução dos testes de negócio. Regras propostas RN01–RN06 e decisões de modelagem/design aguardam aprovação listada em [DECISOES.md](../DECISOES.md). Não iniciar B01 ou a Fase 02 nesta execução.

## Resultado da Fase 02

B01–B06 concluídas. Banco inicial vazio recebeu schema não destrutivo e seed reproduzível (3 usuários/6 chamados); app disponível em http://localhost:8082, containers saudáveis. RF01–RF05 funcionais e RS01–RS10 implementados, sujeitos à auditoria final. Verificações reais, falhas corrigidas e limites em [TESTES.md](TESTES.md). Infraestrutura/porta/credenciais e skills preservadas; nenhum rebuild ou instalação.

Sem navegador gráfico disponível nesta execução: comportamento responsivo implementado em CSS/HTML, revisão renderizada e acessibilidade aprofundada pendentes da Fase 03. B07 não executada; doze testes finais, revisão Impeccable e entrega continuam pendentes.

## Resultado vigente da Fase 03

TS01–TS12: **12 aprovados, zero reprovados/não testados**; RF01–RF05 verificados e RS01–RS10 com evidências. Nenhuma vulnerabilidade concreta encontrada no escopo; refinamento visual V01 corrigido e retestado. Dados originais, infraestrutura/8082/credenciais e skills preservados. Revisão real em Chromium desktop/móvel concluída; evidências e detalhes em [TESTES.md](TESTES.md).

B07 fica com encerramento integral pendente porque Impeccable não está disponível para a revisão específica planejada. Não simular cumprimento dessa ferramenta. Não há pendência funcional ou de teste obrigatório identificada. Entregáveis locais preparados; identificação/revisão do aluno e envio ao professor não confirmados. Sem novos commits/push/publicação.

## Registro histórico preservado — Fase 00

O trecho abaixo é o registro original da infraestrutura, não o roadmap vigente. A referência histórica à porta 8080 descreve o padrão do exemplo; o ambiente local permanece em 8082. A antiga reserva de camadas/placeholders foi substituída pela [diretriz atual](../ARQUITETURA.md), sem alterar o histórico.

# Planejamento — Fase 00

Objetivo: disponibilizar ambiente local reproduzível para as próximas etapas. A autorização atual limita-se à infraestrutura.

| Tarefa | Critério de aceitação | Estado |
|---|---|---|
| Preservar estrutura e arquivos existentes | .env e materiais mantidos | Concluído |
| Configurar Apache/PHP/Composer | Somente public/; extensões e autoload válidos | Validado; resultados em TESTES.md |
| Configurar MySQL | Usuário distinto de root, utf8mb4, volume persistente, sem porta publicada | Validado; resultados em TESTES.md |
| Página temporária | PDO SELECT 1, HTTP 200/503 sem segredos | Validado; resultados em TESTES.md |
| Proteção de segredos | ignore Git e Docker, senhas externas | Implementado |
| Documentação e placeholders | Estado e limitações explícitos | Concluído |

Dependências: Docker acessível, imagens públicas, porta 8080 livre e `.env.local` válido. O arquivo `.env` anterior foi preservado, mas não é utilizável pelo Compose; todos os comandos indicam o arquivo local alternativo.

A fonte AF.pdf exige, na entrega final, RF01–RF05, RS01–RS10, modelagem users/tickets 1:N, código, scripts de criação e inicialização, README, PLANEJAMENTO, SEGURANCA, TESTES, PROMPTS e histórico Git incremental, além da validação individual. Isso **não significa implementação nesta fase**. A atividade valoriza segurança e validação acima do visual.

PHP 8.4, MySQL 8.4, Docker, Bootstrap e separação modular são restrições do prompt de inicialização; não são apresentadas como decisões confirmadas pelo professor. As aulas de planejamento, PRD/plano e implementação incremental orientam backlog, dependências, evidências e aprovação antes da implementação de negócio. docs/CONTEXTO.md contém propostas e extensões, sem evidência de PRD aprovado; não foi tratado como autorização adicional.

Critérios de infraestrutura atendidos nos testes locais; revisão visual em navegador e publicação HTTPS permanecem fora da validação realizada. Serviços locais disponíveis em http://localhost:8082.

Fases seguintes permanecem pendentes: planejamento/PRD aprovado, modelagem, autenticação e autorização, CRUD/painel, auditoria e entrega. Não há backlog de negócio autorizado nesta fase. O status final da validação da infraestrutura consta em TESTES.md.

Pendência adicional observada na conferência da Fase 03: sete materiais auxiliares em docs/source deixaram de estar presentes durante a execução, sem remoção efetuada pelo agente; AF.pdf permaneceu íntegro. Verificar essa alteração externa; não reconstruir fontes privadas.
