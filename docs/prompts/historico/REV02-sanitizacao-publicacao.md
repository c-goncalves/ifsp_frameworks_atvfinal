
# REV02 — Auditoria de privacidade e sanitização para publicação

## 1. Contexto

O HelpDesk é um MVP acadêmico desenvolvido para a disciplina de Desenvolvimento Full Stack.

As fases 00–02 estão concluídas. A Fase 03 teve auditoria funcional e de segurança executada, com os 12 testes obrigatórios aprovados.

Antes de publicar o repositório no GitHub, precisamos eliminar informações pessoais, identificadores locais, credenciais e detalhes desnecessários do ambiente de desenvolvimento.

Atue como especialista em segurança da informação, privacidade e publicação segura de código-fonte.

O objetivo é tornar o repositório genérico, portátil, reproduzível e adequado para publicação pública.

## 2. Restrições

- Não altere regras de negócio.
- Não redesenhe a aplicação.
- Não modifique a infraestrutura funcional.
- Preserve a porta 8082.
- Preserve o banco e os volumes.
- Preserve as contas fictícias.
- Preserve os resultados dos testes.
- Não instale dependências desnecessárias.
- Não envie arquivos para serviços externos.
- Não execute push.
- Não reescreva o histórico Git sem autorização específica.
- Não exclua materiais originais ou backups locais.
- Não tente recuperar os sete materiais auxiliares desaparecidos nesta execução.

## 3. Auditoria de informações pessoais

Inspecione todos os arquivos relevantes, incluindo arquivos ocultos, versionados, não versionados e potencialmente publicáveis.

Procure informações como:

- Nome completo do desenvolvedor.
- Nomes de usuários locais.
- Identificadores acadêmicos e matrícula.
- E-mails pessoais.
- Telefones.
- Endereços pessoais.
- Hostnames.
- Nomes de computadores.
- Domínios pessoais.
- Endereços IP privados ou públicos associados ao desenvolvedor.
- Caminhos absolutos do Windows, Linux e WSL.
- Identificadores de contas.
- URLs de serviços privados.
- Informações de hardware pessoal.
- Identificadores de sessões.
- Dados pessoais presentes em exemplos, comentários e logs.

Identifique especialmente caminhos contendo nomes de usuários em /home/, /mnt/c/Users/ e C:\Users\.

A busca não deve depender exclusivamente de uma lista de nomes conhecidos. Identifique também padrões genéricos de informações pessoais.

Não reproduza os valores sensíveis encontrados no terminal, nos relatórios ou na documentação.

## 4. Arquivos que devem ser inspecionados

Inclua:

- Todos os arquivos Markdown.
- Código PHP, SQL, JavaScript, HTML e CSS.
- Dockerfile e compose.yaml.
- Configurações Docker, Apache e PHP.
- composer.json e composer.lock.
- AGENTS.md.
- Skills.
- Prompts atuais e históricos.
- README.md.
- Documentação acadêmica.
- Scripts de testes.
- Logs e relatórios.
- Evidências.
- Screenshots.
- Arquivos JSON, YAML, XML e TXT.
- Arquivos ocultos.
- Arquivos compactados potencialmente publicáveis.
- Metadados de imagens e documentos.
- Configurações de IDE.
- Arquivos Zone.Identifier.
- Links simbólicos e seus destinos.

Não ignore os prompts históricos: eles podem conter caminhos absolutos e informações pessoais provenientes das interações anteriores.

## 5. Padronização dos caminhos

Substitua caminhos absolutos específicos do computador por referências portáteis.

Utilize, conforme o contexto:

- Caminhos relativos à raiz do projeto.
- `./docs/`
- `./tests/`
- `$HOME`
- `<diretorio-do-projeto>`
- Variáveis de ambiente.
- Caminhos internos dos containers, quando necessários.

Exemplo de comando genérico:

```bash
cd <diretorio-do-projeto>
docker compose --env-file .env.local up -d --build --wait
```

Preserve caminhos técnicos necessários ao funcionamento do Docker, como `/var/www/html/public`.

Não substitua caminhos indiscriminadamente em código executável. Verifique o contexto e a portabilidade antes de alterar.

Remova links Markdown que apontem para arquivos absolutos do computador do desenvolvedor. Substitua por links relativos válidos dentro do repositório.

## 6. Identificação do autor

Torne a documentação pública genérica.

Utilize referências como:

- Desenvolvedor.
- Autor do projeto.
- Estudante.
- Equipe de desenvolvimento.
- Projeto acadêmico de Desenvolvimento Full Stack.

Remova nomes completos, matrículas e demais identificadores pessoais dos arquivos destinados à publicação.

Não invente nomes ou identificações acadêmicas.

Caso a identificação do aluno seja obrigatória para a entrega ao professor, mantenha-a separadamente em um documento local não versionado.

Preserve informações institucionais públicas que sejam necessárias para contextualizar a atividade.

## 7. Credenciais e segredos

Audite a presença de:

- Senhas.
- API keys.
- Tokens.
- Chaves SSH.
- Chaves privadas.
- Cookies.
- Tokens CSRF.
- Strings de conexão.
- Credenciais MySQL.
- Credenciais de serviços externos.
- Arquivos de autenticação.
- Dumps de banco.
- Dados de sessão.
- Configurações privadas.

Verifique especialmente:

- `.env`
- `.env.local`
- `.env.demo.json`
- `.env.example`
- Scripts de inicialização.
- Arquivos de testes.
- Logs.
- Relatórios de auditoria.
- Histórico Git.

Preserve os arquivos locais necessários à execução, mas garanta que não sejam versionados.

O `.env.example` deve conter somente placeholders ou valores demonstrativos não sensíveis.

Preserve os endereços fictícios:

- carlos@example.test
- mariana@example.test
- roberto@example.test

Não publique as senhas locais dessas contas.

Garanta que um usuário que clone o repositório possa gerar suas próprias credenciais demonstrativas seguindo o README.

Se encontrar uma credencial real no histórico, indique a necessidade de revogação ou rotação. A remoção do arquivo não é suficiente.

Não altere automaticamente credenciais reais ou locais.

## 8. Evidências e metadados

Inspecione as oito capturas existentes e quaisquer outras evidências.

Verifique visualmente:

- Barra de endereços.
- Abas do navegador.
- Nome de usuário.
- Área de trabalho.
- Caminhos de arquivos.
- Notificações.
- E-mails.
- Dados de sessão.
- Informações pessoais visíveis.

Inspecione também metadados EXIF, XMP e outros campos de identificação.

Remova metadados pessoais desnecessários das cópias destinadas à publicação.

Caso uma captura contenha dados pessoais visíveis, produza uma versão sanitizada ou exclua-a do conjunto publicável, preservando a original localmente.

Não modifique imagens de maneira que falsifique evidências ou resultados de testes.

Verifique os relatórios de auditoria para garantir que não contenham cookies, tokens, credenciais ou dados pessoais.

## 9. Materiais originais da disciplina

Preserve localmente os materiais fornecidos pelo professor.

Não publique automaticamente:

- HTML exportado do Moodle.
- PDFs originais da disciplina.
- Arquivos de identificação do Moodle.
- URLs privadas de atividades.
- Dados de sessões autenticadas.
- Materiais com informações de terceiros.

Garanta que `docs/source/` esteja protegido pelo .gitignore.

Os materiais originais não devem ser necessários para executar a aplicação.

Não reproduza conteúdo privado desses materiais na documentação pública.

## 10. Gitignore e Dockerignore

Revise `.gitignore` e `.dockerignore`.

Garanta a proteção adequada de:

- Arquivos de ambiente privados.
- Credenciais demonstrativas locais.
- Materiais acadêmicos privados.
- Backups.
- Dumps.
- Logs sensíveis.
- Arquivos temporários.
- Caches.
- Configurações pessoais de IDE.
- Arquivos de sistema operacional.
- Dependências locais.
- Metadados desnecessários.
- Evidências originais contendo informações privadas.

Preserve os arquivos de configuração genéricos necessários para reproduzir a aplicação.

Verifique se algum arquivo ignorado já está rastreado pelo Git.

Lembre-se de que adicionar um arquivo ao .gitignore não remove automaticamente suas versões anteriores do histórico.

## 11. Auditoria completa do Git

O repositório possui quatro commits anteriores e alterações referentes à auditoria final.

Inspecione:

- Arquivos rastreados.
- Arquivos em staging.
- Arquivos não rastreados.
- Arquivos ignorados relevantes.
- Todos os commits existentes.
- Mensagens de commit.
- Nome e e-mail dos autores.
- Nome e e-mail dos committers.
- Branches.
- Tags.
- Stashes existentes.
- Referências remotas.
- Objetos históricos que possam conter dados privados.

Verifique especialmente se informações removidas da versão atual continuam presentes nos commits anteriores.

Não imprima valores sensíveis durante a auditoria.

Se encontrar informações pessoais ou segredos no histórico:

1. Identifique o arquivo, commit e categoria da informação, sem reproduzir o valor.
2. Informe se a informação poderá ser publicada.
3. Proponha uma estratégia de sanitização do histórico.
4. Preserve a estrutura lógica dos quatro commits sempre que possível.
5. Não fabrique datas ou versões anteriores.
6. Solicite autorização antes de reescrever o histórico.

Não execute git filter-repo, reset destrutivo, rebase de sanitização, limpeza de reflog, garbage collection destrutiva ou force push sem autorização específica.

Verifique também se a identidade Git utiliza e-mail pessoal.

Quando necessário, proponha a utilização do endereço noreply fornecido pelo GitHub e uma identidade pública escolhida pelo desenvolvedor.

Não invente esse endereço.

## 12. Sanitização dos relatórios e prompts

Atualize documentos, comentários e prompts históricos que contenham informações privadas.

Preserve:

- Objetivos originais.
- Decisões técnicas.
- Requisitos.
- Resultados.
- Histórico das fases.
- Evidências de utilização da IA.
- Justificativas acadêmicas.

Registre que os documentos históricos foram sanitizados para publicação, sem alterar seu conteúdo técnico.

Não inclua no relatório de sanitização os valores pessoais removidos.

Não transforme o próprio relatório em uma nova fonte de vazamento.

## 13. Validação após sanitização

Realize uma nova busca direcionada por informações sensíveis após as alterações.

Verifique:

- Ausência de caminhos pessoais nos arquivos publicáveis.
- Ausência de identificadores pessoais desnecessários.
- Ausência de segredos nos arquivos publicáveis.
- Validade dos links relativos modificados.
- Portabilidade das instruções do README.
- Proteção dos arquivos locais.
- Integridade das evidências sanitizadas.
- Situação do histórico Git.
- Ausência de alterações funcionais indevidas.
- Possibilidade de executar a aplicação após clonar o repositório.

Se apenas documentação e metadados forem modificados, não repita a auditoria funcional completa.

Se arquivos executáveis forem modificados, execute somente as verificações afetadas.

Diferencie claramente:

- Árvore de trabalho sanitizada.
- Histórico Git sanitizado.
- Repositório efetivamente pronto para publicação.

Não declare que o projeto está livre de informações pessoais se ainda existirem pendências no histórico.

## 14. Economia de tokens

- Faça buscas direcionadas e automatizadas.
- Reaproveite os resultados existentes.
- Utilize scripts Python ou ferramentas já disponíveis quando conveniente.
- Evite analisar dependências de terceiros integralmente.
- Limite logs e saídas.
- Não repita testes desnecessários.
- Não instale ferramentas sem necessidade.
- Não refatore funcionalidades fora do escopo.
- Encerre ao atingir os critérios de aceitação.
- Não comprometa segurança ou privacidade para economizar tokens.

## 15. Critérios de aceitação

- Documentação pública genérica e portátil.
- Caminhos pessoais removidos dos arquivos publicáveis.
- Identificadores pessoais desnecessários removidos.
- Credenciais e segredos protegidos.
- Evidências verificadas e sanitizadas.
- Materiais privados excluídos da publicação.
- Gitignore e Dockerignore revisados.
- Histórico Git auditado.
- Identidade dos autores e committers verificada.
- Funcionalidades preservadas.
- Resultados acadêmicos preservados.
- Pendências de privacidade claramente identificadas.

## 16. Relatório final

Apresente uma tabela concisa contendo:

- Categoria de informação encontrada.
- Quantidade de ocorrências.
- Arquivos afetados.
- Tratamento aplicado.
- Situação final.

Informe separadamente:

1. Arquivos modificados.
2. Evidências sanitizadas.
3. Informações protegidas pelo Gitignore.
4. Resultado da auditoria dos quatro commits.
5. Situação da identidade Git.
6. Necessidade de reescrita do histórico.
7. Necessidade de rotação de credenciais.
8. Pendências.
9. Situação de prontidão para publicação.

Registre esta revisão em PROMPTS.md e docs/DECISOES.md sem reproduzir informações pessoais.

Não execute commit, push ou reescrita de histórico automaticamente.

Encerre após a sanitização dos arquivos atuais e a auditoria do histórico Git.
