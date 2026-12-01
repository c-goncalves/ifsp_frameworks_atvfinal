# PRD — planejamento técnico consolidado; aprovação humana pendente

Fase 01 tecnicamente concluída. Este planejamento aguarda aprovação humana e não autoriza a Fase 02. REV01 considerada concluída conforme informação do usuário; a revisão arquitetural não foi reaberta.

Fonte primária: `source/AF.pdf`, material privado disponível localmente. [CONTEXTO.md](CONTEXTO.md) é uma proposta anterior preservada; suas extensões não são automaticamente obrigatórias.

| ID | Escopo obrigatório do AF.pdf |
|---|---|
| RF01 | Cadastro de funcionário com nome, e-mail único, senha e confirmação; perfil público fixo de funcionário; administrador criado por script |
| RF02 | Login, sessão autenticada, redirecionamento por perfil e logout |
| RF03 | Chamados com título, descrição, categoria, prioridade, status, resposta, data e autor; funcionário consulta os próprios; administrador consulta todos, identifica autor, responde e exclui |
| RF04 | Criação pendente; funcionário edita/exclui somente os próprios pendentes; administrador altera status; fluxo pendente → em atendimento → resolvido |
| RF05 | Indicadores dinâmicos do banco respeitando o perfil e a propriedade dos chamados |
| RS01 | password_hash e password_verify |
| RS02 | Sessão validada no back-end para páginas privadas |
| RS03 | Autorização por perfil no servidor |
| RS04 | PDO com prepared statements |
| RS05 | Escape de conteúdo na saída HTML |
| RS06 | Verificação da propriedade dos registros contra IDOR |
| RS07 | Tokens CSRF nas operações que alteram dados |
| RS08 | Regenerar ID no login e invalidar sessão no logout |
| RS09 | Validação de dados no servidor |
| RS10 | Impedir atribuição de perfil administrativo por funcionário |

Menu dinâmico por perfil: requisito adicional preservado pelo prompt de migração registrado em [PROMPTS.md](agents/PROMPTS.md) (arquivo original ausente na árvore atual), sem substituir RS02/RS03. Não atribuir essa exigência ao professor sem outra fonte.

Pesquisa, paginação, auditoria de ações, bloqueio temporário de login e expiração por inatividade são opcionais após o MVP; não incluí-los como obrigatórios. Os doze testes de segurança permanecem previstos em [TESTES.md](agents/TESTES.md).

Backlog e dependências ficam em [PLANEJAMENTO.md](agents/PLANEJAMENTO.md); modelagem e rotas em [ARQUITETURA.md](ARQUITETURA.md); vínculos em [RASTREABILIDADE.md](RASTREABILIDADE.md).

## Problema, objetivo e MVP

Contexto e público em [PRODUCT.md](agents/PRODUCT.md): funcionários precisam abrir e acompanhar suas solicitações; administradores precisam atendê-las sem exposição indevida de dados. Sucesso do MVP significa executar cadastro → login → abertura → atendimento → resolução, com isolamento entre funcionários e controles de segurança verificáveis.

Incluído: todos os RF/RS acima, menu por perfil, lista e detalhe de chamados, painel com três contagens reais e dados fictícios de demonstração. Uma única aplicação e duas tabelas; sem integração externa, API, anexos ou gestão de usuários. Não há requisito de publicação pública; preservar execução local em 8082.

## MoSCoW

| Classe | Itens e justificativa |
|---|---|
| Must | RF01–RF05 e RS01–RS10, sem exceção: obrigatórios no AF.pdf. Menu por perfil e interface responsiva/acessível: exigidos no planejamento. Dados fictícios e doze casos de auditoria: necessários à demonstração acadêmica. |
| Should | Pesquisa e filtros, auditoria de ações, bloqueio temporário de login e expiração por inatividade: úteis, opcionais e avaliados só depois do MVP. Não estão no backlog obrigatório. |
| Could | Paginação: conveniência posterior para volume maior; desnecessária à pequena base demonstrativa. |
| Won't neste MVP | Anexos, notificações, recuperação de senha, promoção de usuários por interface, múltiplas respostas, reabertura, API e serviços adicionais. Não implementar sem nova autorização. |

Should/Could não comprometem a conclusão acadêmica e não autorizam trabalho adicional.

## Histórias e critérios de aceitação

Todos os critérios abaixo são planejados, não resultados de testes. Casos S01–S12 e F01–F09 estão definidos em [TESTES.md](agents/TESTES.md).

| História | Como usuário, quero… | Critérios observáveis de aceitação |
|---|---|---|
| HU01 | Visitante: cadastrar-me como funcionário | Nome/e-mail/senha/confirmação válidos criam exatamente um funcionário. E-mail duplicado, dados inválidos ou confirmação divergente não gravam. Campo de perfil manipulado não promove a administrador. Senha persistida somente como hash. Após cadastro, redirecionar ao login, sem autenticação automática. |
| HU02 | Funcionário/administrador: entrar e sair com segurança | Credenciais válidas iniciam sessão com novo ID e levam ao painel correspondente; inválidas mostram mensagem genérica. Sem sessão, páginas privadas redirecionam ao login. Logout POST com CSRF válido invalida sessão e cookie; reutilizar cookie anterior não abre página privada. |
| HU03 | Funcionário: abrir chamado | Título/descrição/categoria/prioridade válidos criam um registro com autor da sessão, status pendente, resposta nula e data do servidor. Manipular autor/status/resposta não altera os valores controlados pelo servidor. Dados inválidos não gravam. |
| HU04 | Funcionário: listar e consultar meus chamados | Lista e detalhe mostram apenas registros próprios, incluindo campos do RF03, status e eventual resposta. Alterar ID para chamado alheio ou inexistente retorna 404 sem revelar dados. Base vazia mostra orientação e ação para abrir chamado. |
| HU05 | Funcionário: corrigir ou excluir meu chamado pendente | Pode editar somente título, descrição, categoria e prioridade do próprio pendente, e excluir após confirmação com POST/CSRF. Chamado em atendimento/resolvido não é alterado/excluído; mesmo via requisição direta. Negativa não muda o banco. |
| HU06 | Administrador: consultar todos e identificar autores | Lista e detalhe abrangem todos os chamados, com nome e e-mail fictícios do autor. Funcionário em rota administrativa recebe 403. Chamado inexistente retorna 404. |
| HU07 | Administrador: atender e responder | Só administrador avança pendente → em atendimento → resolvido, sem saltar ou retroceder. Resposta única não vazia pode ser registrada/editada em qualquer status; funcionário não a altera. POST de status/resposta exige CSRF e não muda proprietário ou conteúdo do funcionário. |
| HU08 | Administrador: excluir qualquer chamado | Pode excluir fisicamente chamado de qualquer funcionário em qualquer status após confirmação e POST/CSRF. GET não exclui; requisição sem autorização não grava. |
| HU09 | Funcionário/administrador: acompanhar painel e navegação próprios do perfil | Três contagens calculadas no banco (pendente/em atendimento/resolvido), restritas ao funcionário ou globais ao administrador; valores acompanham alterações sem números fixos. Menu oferece apenas ações do perfil, incluindo logout. URL direta continua protegida. |
| HU10 | Responsável pela demonstração: preparar base fictícia reproduzível | Schema cria users/tickets relacionadas. Script CLI cria Roberto administrador, Carlos e Mariana funcionários e chamados distintos cobrindo os três status, usando hashes e senhas fictícias fornecidas localmente, sem exibi-las. Reexecução não duplica nem apaga dados existentes; inconsistência exige diagnóstico, sem reset automático. |

Todas as histórias aplicam os controles RS pertinentes, não apenas o fluxo de sucesso. Critérios específicos de RS01–RS10 estão em [SEGURANCA.md](agents/SEGURANCA.md), evitando repeti-los em cada história.

## Matriz de permissões

| Operação | Visitante | Funcionário | Administrador |
|---|---|---|---|
| Cadastro público / login | Sim, cria apenas funcionário | Redirecionado ao próprio painel | Redirecionado ao próprio painel |
| Logout / painel privado | Não | Próprio contexto | Contexto global |
| Abrir chamado | Não | Sim | Fora do MVP |
| Listar / consultar chamado | Não | Apenas próprios, qualquer status | Todos, com autor |
| Editar título/descrição/categoria/prioridade | Não | Próprio pendente | Fora do MVP |
| Excluir chamado | Não | Próprio pendente | Qualquer chamado/status |
| Alterar status / responder | Não | Não | Sim, conforme HU07 |
| Escolher autor ou promover perfil por HTTP | Não | Não | Não; não há interface de promoção |
| Inicializar administrador | Não por HTTP | Não | Somente script CLI autorizado |

Sem sessão: redirecionamento ao login antes de processar dados. Perfil inadequado: 403. Funcionário com ID alheio/inexistente: 404. Próprio chamado com status que impede alteração: 403. Dados inválidos ou transição inválida: 422; CSRF inválido: 403; método não permitido: 405. Sucesso de POST: redirecionamento 303 para evitar reenvio.

## Regras propostas que aguardam aprovação humana

RN01: exclusão física com confirmação; não há lixeira. RN02: transições sequenciais, sem salto, retrocesso ou reabertura. RN03: uma resposta administrativa editável, permitida em qualquer status; resposta não é condição obrigatória de resolução. RN04: administrador atende e exclui, mas não abre chamados nem edita o conteúdo do funcionário. RN05: e-mail normalizado com trim e minúsculas, único sem diferenciar caixa; sem edição de usuários. RN06: limites de entrada definidos abaixo e seed CLI sem redefinir senhas existentes. Essas escolhas detalham lacunas do AF.pdf; não são decisões humanas já aprovadas.

A restrição do funcionário por proprietário/status, status inicial pendente, cadastro público sem privilégios e exclusão de qualquer chamado pelo administrador são requisitos expressos, não opções a relaxar.

| Entrada | Validação proposta no servidor |
|---|---|
| Nome | 2–100 caracteres após trim |
| E-mail | Até 254 caracteres, formato aceito pelo validador de e-mail PHP; normalização RN05 |
| Senha | 8–64 bytes UTF-8, sem trim; confirmação idêntica; nunca reapresentar senha |
| Título | 3–150 caracteres após trim |
| Descrição | 10–10000 caracteres após trim, texto simples |
| Resposta | 1–10000 caracteres após trim quando enviada; texto simples; ausência inicial é NULL |
| Categoria | hardware, software, rede ou outros, por lista permitida |
| Prioridade | baixa, media ou alta; rótulo visual “média” |
| Status | pendente, em_atendimento, resolvido; controlado pelo servidor |
| Identificador | Inteiro positivo válido; não confiar na URL nem em campo oculto |

Números dos limites são propostas técnicas proporcionais ao exercício. Não interpretar tags como HTML em descrição/resposta; preservar o texto e escapar na saída.
