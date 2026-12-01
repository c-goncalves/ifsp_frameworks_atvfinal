# Arquitetura

## Estado

Diretriz da migração: monólito modular simples em PHP nativo, páginas renderizadas no servidor, PDO e componentes Bootstrap compartilhados. Infraestrutura da Fase 00 preservada. REV01 considerada concluída conforme informação do usuário. O detalhamento de rotas e modelagem da Fase 01 está abaixo, sem reabrir a arquitetura; aprovação humana do planejamento permanece pendente.

## Responsabilidades

- `public/`: único DocumentRoot; hoje contém a página temporária e assets. Páginas em auth/, employee/ e admin/ só serão criadas quando tiverem função concreta na implementação.
- `src/Config/Database.php`: conexão PDO existente e funcional, com autoload HelpDesk via Composer inalterado.
- `src/Security/`: reservado a funções compartilhadas de sessão, autorização e proteção das operações.
- `src/Repositories/`: reservado a SQL compartilhado quando evitar duplicação. Não exige uma camada para cada entidade ou operação.
- `templates/components/` e `templates/errors/`: componentes e respostas reutilizáveis futuros.
- `database/`: schema e seed reservados. Relação users 1:N tickets exigida no AF.pdf; modelo definido abaixo, scripts pendentes da Fase 02 autorizada.
- `tests/`: espaço de testes, sem exigir PHPUnit ou Playwright. Preferir HTTP/Python existente, banco e navegador.
- `docker/`, Dockerfile, compose.yaml e Composer: preservados; instruções de execução no [README](../README.md).

Sem Controllers, Services, Middleware e Validators como diretórios obrigatórios. Validações e regras podem ser funções/classes compartilhadas em local coerente, sem duplicação nem perda dos controles de [segurança](agents/SEGURANCA.md). Sem API REST, ORM, microsserviços ou injeção de dependência complexa sem requisito concreto.

## Fluxo proposto para a implementação

Página PHP recebe a requisição → verifica sessão e permissão no servidor → valida entrada/CSRF quando aplicável → consulta PDO parametrizada com restrição de propriedade e status → renderiza componentes com escape da saída. O menu reflete o perfil, mas não substitui as verificações no servidor.

## Inventário da reorganização

Removidos apenas `.gitkeep` e diretórios sem código em `src/Controllers/`, `src/Services/`, `src/Middleware/`, `src/Validators/`, `templates/auth/`, `templates/employee/` e `templates/admin/`. A busca não encontrou imports ou configurações dependentes desses caminhos; referências nas fontes históricas são preservadas como registro.

Preservados: Config/Database.php; reservas Security, Repositories, components e errors; tests/Unit, Integration e E2E como organização opcional existente; schema/seed; assets vazios preexistentes, documentos originais e prompts. Não foram criadas páginas ou pastas para reproduzir a árvore de referência. Docker copia src/ e templates/ de forma geral e o autoload aponta para src/, sem alteração necessária.

Detalhamento da Fase 01 a seguir, alinhado ao [PRD](PRD.md). Não há SQL executado ou arquivo de código implementado nesta fase.

## Páginas e operações planejadas

Caminhos são contratos para implementação futura, não páginas já existentes. GET renderiza; POST altera dados. Apenas login/cadastro são públicos; o bootstrap comum deve anteceder qualquer saída das páginas privadas. Helpers compartilhados de sessão, perfil, CSRF, validação e escape ficam em src/Security/, sem adicionar camadas fixas.

| Caminho em public/ | Método | Acesso e finalidade |
|---|---|---|
| index.php | GET | Confere PDO (503 se falhar) e redireciona ao login/painel por sessão; substituição só na Fase 02 |
| auth/register.php | GET/POST | Visitante; HU01 |
| auth/login.php | GET/POST | Visitante; HU02 |
| auth/logout.php | POST | Sessão válida e CSRF; HU02 |
| employee/index.php | GET | Funcionário; painel e lista própria, HU04/HU09 |
| employee/create.php | GET/POST | Funcionário; HU03 |
| employee/ticket.php | GET | Funcionário proprietário; detalhe HU04 |
| employee/edit.php | GET/POST | Funcionário proprietário de pendente; HU05 |
| employee/delete.php | POST | Funcionário proprietário de pendente; HU05 |
| admin/index.php | GET | Administrador; painel e lista global HU06/HU09 |
| admin/ticket.php | GET | Administrador; detalhe e formulários de atendimento HU06/HU07 |
| admin/status.php | POST | Administrador; transição HU07 |
| admin/response.php | POST | Administrador; resposta HU07 |
| admin/delete.php | POST | Administrador; exclusão HU08 |

Confirmação de exclusão usa formulário Bootstrap no detalhe ou lista; sem rota de alteração por GET e sem dependência de JavaScript para proteção. Bootstrap permanece local, respeitando a CSP existente. Aplicar respostas e matriz de acesso definidas no PRD. Rotas físicas não exigem router ou API. O healthcheck existente acessa /: manter SELECT 1 antes do redirecionamento, retorno 503 em falha e destino de redirecionamento funcional em sucesso; B06 verifica esse contrato, sem alterar agora a infraestrutura.

## Modelo relacional proposto

InnoDB, utf8mb4 e collation utf8mb4_unicode_ci existentes. Uma user possui zero ou vários tickets; cada ticket pertence a exatamente uma user. IDs INT UNSIGNED AUTO_INCREMENT: suficientes ao MVP, simples e compatíveis com FK; não dependem de IDs difíceis de adivinhar para segurança.

### users

| Campo | Tipo | Restrição / padrão |
|---|---|---|
| id | INT UNSIGNED | PK, auto incremento, NOT NULL |
| nome | VARCHAR(100) | NOT NULL, sem default; validação do PRD |
| email | VARCHAR(254) | NOT NULL, UNIQUE, normalizado antes de gravar |
| password_hash | VARCHAR(255) | NOT NULL; acomoda hash de password_hash; sem senha/confirmação em texto |
| perfil | ENUM('funcionario','administrador') | NOT NULL DEFAULT 'funcionario'; servidor fixa perfil público |
| created_at | DATETIME | NOT NULL DEFAULT CURRENT_TIMESTAMP |

### tickets

| Campo | Tipo | Restrição / padrão |
|---|---|---|
| id | INT UNSIGNED | PK, auto incremento, NOT NULL |
| user_id | INT UNSIGNED | NOT NULL, FK users(id), ON DELETE RESTRICT / ON UPDATE RESTRICT |
| titulo | VARCHAR(150) | NOT NULL; sem default |
| descricao | TEXT | NOT NULL; limite de 10000 caracteres no servidor |
| categoria | ENUM('hardware','software','rede','outros') | NOT NULL; escolha obrigatória |
| prioridade | ENUM('baixa','media','alta') | NOT NULL; escolha obrigatória |
| status | ENUM('pendente','em_atendimento','resolvido') | NOT NULL DEFAULT 'pendente' |
| resposta | TEXT | NULL DEFAULT NULL; limite de 10000 caracteres quando preenchida |
| created_at | DATETIME | NOT NULL DEFAULT CURRENT_TIMESTAMP |
| updated_at | DATETIME | NOT NULL DEFAULT CURRENT_TIMESTAMP, atualizado automaticamente nas alterações |

Índices: UNIQUE users(email), índice composto tickets(user_id,status) que também atende a FK e listas/contagens próprias, índice tickets(status) para painel global. Sem índices extras ou tabela de respostas. ENUM mantém listas fechadas simples; alternativa de tabelas de domínio acrescentaria joins sem benefício acadêmico. TEXT comporta até 10000 caracteres UTF-8; limites e campos obrigatórios são validados também pelo servidor, não apenas NOT NULL.

Conexões de negócio usarão timezone de sessão MySQL +00:00 para timestamps UTC; apresentação usa America/Sao_Paulo. A conexão ainda não é alterada nesta fase. FK RESTRICT evita exclusão indireta de chamados; exclusão de usuário não faz parte do MVP. Só a aplicação garante que o autor autenticado é funcionário; FK garante existência, não perfil.

E-mail normalizado e UNIQUE no banco: tratar colisão de cadastro concorrente como erro de validação, sem expor SQL. Atualizações/exclusões do funcionário devem conter id, user_id e status pendente no predicado; transição administrativa deve comparar também o status anterior. Se nenhuma linha corresponder, recusar sem sobrescrever alteração concorrente. Não é necessário versionamento, event sourcing ou bloqueio global para o MVP.

Seed CLI na Fase 02: Roberto administrador e Carlos/Mariana funcionários, e-mails fictícios em example.test e chamados distintos cobrindo três status. Senhas fictícias fornecidas por ambiente local, sem alterar credenciais de banco existentes nem gravá-las no Git/logs. Identificar usuários por e-mail, executar em transação e não duplicar os exemplos nem redefinir senha em reexecução. Se a base estiver inconsistente, abortar com mensagem genérica e preservar dados. Scripts SQL de inicialização só executam automaticamente no primeiro volume vazio; aplicar schema posteriormente exige comando explícito documentado, sem apagar o volume. Nenhuma tabela foi criada agora.
