# HelpDesk

Sistema interno acadêmico de chamados para funcionários e administradores. **MVP implementado e validado localmente**, com cadastro, autenticação, autorização, CRUD, atendimento administrativo e painéis reais. Requisitos finais: RF01–RF05 e RS01–RS10 do AF.pdf, consultado localmente e excluído do Git.

## Tecnologias

PHP 8.4, Apache, MySQL 8.4, PDO, Composer 2, HTML5, CSS3, Bootstrap 5.3.9 local e Docker Compose. JavaScript nativo reservado às próximas fases; sem framework ou servidor Node.js.

## Estrutura

- `public/`: único DocumentRoot; `assets/` contém recursos públicos.
- `src/Config/`: conexão PDO existente; Security contém controles compartilhados e Repositories concentra consultas de chamados.
- `templates/components/ui.php`: layout, formulários e apresentação compartilhados.
- `database/`: schema não destrutivo e seed CLI idempotente.
- `docker/`: configurações PHP e Apache.
- `tests/Integration/smoke.py`: verificações incrementais HTTP/PDO com Python padrão.
- `skills/`: instruções concisas php-bootstrap e helpdesk.
- `docs/`: decisões, prompts e documentos iniciais; source privado e evidências locais.

## Executar

Execute os comandos a partir da raiz do projeto, independentemente do diretório local escolhido.

Requer Docker Engine com Compose e acesso ao daemon. Não é necessário instalar PHP ou Composer no host.

Nesta cópia, `.env` preexistente foi preservado, mas não é um dotenv válido. Use explicitamente `.env.local`, gerado com senhas aleatórias e permissão 0600. Em um clone novo:

```bash
cp .env.example .env.local
chmod 600 .env.local
```

Edite `.env.local` e substitua as duas senhas ilustrativas por senhas aleatórias distintas; nunca publique esse arquivo. `DB_USERNAME` deve ser diferente de root. `DB_HOST=db` e `DB_PORT=3306` são os endereços internos; `APP_PORT=8080` é a porta local. APP_URL deve corresponder à URL real. APP_DEBUG é reservado e não habilita exibição pública de erros.

```bash
mkdir -p vendor
docker compose --env-file .env.local config --quiet
docker compose --env-file .env.local up -d --build --wait
```

Para reproduzir o ambiente validado, configure APP_PORT=8082 e APP_URL=http://localhost:8082 em `.env.local` após copiar o exemplo. Acesse http://localhost:8082. Compose e exemplo mantêm 8080 como padrão configurável; nenhum endereço externo é necessário. A entrada executa `SELECT 1` e redireciona ao login ou painel do perfil. Falha de banco retorna 503 genérico; o healthcheck acompanha o redirecionamento sem autenticação.

```bash
docker compose --env-file .env.local ps
docker compose --env-file .env.local logs --tail=50 app db
docker compose --env-file .env.local exec app php -m
docker compose --env-file .env.local exec app composer validate --strict
docker compose --env-file .env.local exec app composer dump-autoload --optimize
docker compose --env-file .env.local stop
```

O bind mount é somente leitura; o volume `app_vendor` mantém o autoload gravável pelo Composer. Após alterar composer.json ou classes, regenere o autoload com o comando acima. A imagem também contém autoload para execução sem o bind mount.

## Banco e diagnóstico

O MySQL não publica porta no host. `db_data` preserva os dados. `database/schema.sql` é carregado **apenas na primeira inicialização de um volume vazio**. Alterar o SQL ou as senhas do arquivo de ambiente não altera um banco já inicializado. Migrações e rotação devem ser planejadas posteriormente. Não use `down -v`: remove dados. Nenhum volume existente foi apagado pela implementação.

Em caso de 503, confira healthchecks, DB_HOST, nome do banco e credenciais locais. Não compartilhe `.env*`, saída completa de `compose config`, inspect de ambientes ou logs sem revisão. Conflito na porta: ajuste APP_PORT e APP_URL. Conflito de nomes de containers: inspecione o ambiente antes de remover qualquer serviço.

## Limites e publicação

O serviço fica em 127.0.0.1 por padrão. HTTPS público e proxy ainda precisam de configuração e validação próprias. A página força cookie Secure quando APP_URL usa HTTPS ou APP_ENV=production; o PHP local permite HTTP. O bootstrap comum de sessão aplica essa regra antes de iniciar sessões em todas as páginas. Publicação HTTPS/proxy ainda não foi validada.

Bootstrap distribuído localmente para evitar requisições do navegador a terceiros. Licença em `public/assets/css/BOOTSTRAP-LICENSE.txt`; origem: https://getbootstrap.com/docs/5.3/getting-started/download/ . Helpers de extensões seguem a imagem oficial PHP: https://hub.docker.com/_/php .

Consulte [TESTES.md](docs/agents/TESTES.md) para resultados reais e [PLANEJAMENTO.md](docs/agents/PLANEJAMENTO.md) para o roadmap atual. As responsabilidades dos documentos e a arquitetura simplificada estão em [docs/ARQUITETURA.md](docs/ARQUITETURA.md), com requisitos em [docs/PRD.md](docs/PRD.md). B01–B06 implementadas; TS01–TS12 aprovados na Fase 03 e revisão em Chromium desktop/móvel realizada. Revisão específica Impeccable pendente por indisponibilidade; entrega ao professor não confirmada.

## Preparar banco e contas fictícias

Na cópia atual o schema e seed já foram aplicados: Carlos e Mariana são funcionários; Roberto é administrador. E-mails: `carlos@example.test`, `mariana@example.test` e `roberto@example.test`. Senhas exclusivas desta demonstração estão no arquivo local **`.env.demo.json`**, ignorado pelo Git, permissão 0600 e bloqueado por HTTP. Consulte esse arquivo somente localmente; as senhas não ficam no código nem neste README. Credenciais de banco existentes não foram alteradas.

Em instalação nova, depois de iniciar os containers, aplique explicitamente o schema (também necessário para volumes que já existiam antes da Fase 02):

```bash
docker compose --env-file .env.local exec -T app php -r 'require "vendor/autoload.php"; HelpDesk\Config\Database::connect()->exec(file_get_contents("database/schema.sql"));'
```

Gere o arquivo demonstrativo apenas se ainda não existir; nunca sobrescreva as credenciais de uma base já utilizada:

```bash
python3 - <<'PYDEMO'
import json, os, secrets
from pathlib import Path
p = Path('.env.demo.json')
if not p.exists():
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'w') as f:
        json.dump({n+'@example.test': secrets.token_urlsafe(18)
                   for n in ['carlos', 'mariana', 'roberto']}, f, indent=2)
PYDEMO
docker compose --env-file .env.local exec -T app php database/seed.php < .env.demo.json
```

O seed aceita JSON por stdin para evitar senhas nos argumentos. Reexecução preserva usuários/senhas/chamados existentes e não recria exemplos excluídos. Se contas existentes divergirem das credenciais locais ou perfis previstos, aborta e preserva a transação; diagnostique sem reset. O schema usa CREATE TABLE IF NOT EXISTS: não migra silenciosamente uma tabela incompatível; revise divergências antes de aplicar alterações futuras.

Entre em http://localhost:8082. Funcionário abre, consulta e edita/exclui os próprios pendentes; administrador atende, responde e exclui. As três contagens do painel vêm do banco. Exclusões exigem confirmação e são definitivas. Não existem recuperação de senha ou promoção de perfil por interface.

## Verificação incremental

```bash
python3 tests/Integration/smoke.py
```

Requer Python 3 padrão, acesso local a 8082 e ao Docker. O script cria uma conta fictícia e chamados próprios para verificar o fluxo e remove apenas esses dados ao terminar; preserva o seed. Usa `.env.demo.json` sem mostrar senhas. Não substitui os doze testes finais, revisão manual ou Impeccable da Fase 03. Nenhum framework de testes adicional é necessário.

## Auditoria e entrega local

Identificação acadêmica, quando exigida pelo professor, deve ficar em `docs/IDENTIFICACAO_LOCAL.md`, documento local ignorado pelo Git e excluído da imagem. A documentação pública permanece genérica. Histórico atual contém quatro commits temáticos organizados após a Fase 02, sem versões antigas fabricadas ou datas alteradas. A auditoria não gerou novo commit automático.

```bash
python3 -B tests/Integration/audit.py
# Retestes direcionados quando a mudança justificar:
python3 -B tests/Integration/audit.py --functional-extra
python3 -B tests/Integration/audit.py --visual-only
```

Requer acesso ao Docker e Chromium já instalado (cache Playwright, chromium/google-chrome no PATH ou CHROME_BIN). Não instala dependências nem usa perfil pessoal. Cria registros temporários identificáveis e remove apenas os próprios registros; compara os registros originais antes/depois. Se navegador faltar, TS09 deve ficar Não testado, sem inferir execução de XSS a partir de HTML escapado.

Nesta execução: 12 testes de segurança aprovados, smoke integrado e casos funcionais complementares aprovados; revisão real em 1366px/360px. Nenhuma vulnerabilidade concreta identificada no escopo; não é garantia de segurança absoluta. Tabela refinada para legibilidade e retestada. Impeccable indisponível, HTTPS público e certificação de acessibilidade não validados.

Resultados em [TESTES.md](docs/agents/TESTES.md), índice de [evidências locais](docs/evidencias/README.md) e [respostas de estudo](docs/VALIDACAO_INDIVIDUAL.md). JSON/screenshots sanitizados ficam ignorados por padrão, sem credenciais/cookies/tokens; revise os anexos antes de qualquer envio. Revisão pelo aluno e entrega acadêmica permanecem pendentes. Não publicar `.env*`, vendor ou materiais privados.

## Privacidade e publicação

Arquivos atuais revisados na REV02: prompts históricos usam referências portáteis, evidências mostram somente contas fictícias e as senhas são geradas por cada instalação em arquivos locais ignorados. Os originais dos prompts sanitizados foram preservados em backups locais privados, fora da imagem e do versionamento. Materiais da disciplina não são necessários para executar a aplicação e não devem acompanhar a publicação.

**Histórico de main sanitizado com autorização específica:** os caminhos pessoais foram substituídos, preservando o conteúdo técnico, as mensagens e as datas dos commits. A identidade pública/noreply já configurada foi mantida. Backups e objetos históricos originais permanecem somente locais e privados; não publicar o diretório .git ou backups como arquivos.

O desenvolvedor autorizou posteriormente a sanitização, o commit e o envio da branch main ao origin. Registros em [docs/DECISOES.md](docs/DECISOES.md) e [TESTES.md](docs/agents/TESTES.md). Somente os arquivos elegíveis e a referência sanitizada devem ser enviados; evidências privadas e arquivos locais continuam ignorados.
