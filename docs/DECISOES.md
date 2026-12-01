# Decisões técnicas — Fase 00

Estado: escolhas implementadas pela IA no escopo autorizado, sujeitas a revisão humana.

| Decisão | Justificativa e alternativa | Consequência |
|---|---|---|
| Monólito modular PHP/PDO | Exigência do prompt; framework fora do escopo | Camadas vazias até existir necessidade concreta |
| public/ como único DocumentRoot e raiz negada | Evita servir segredos e materiais; não depender apenas de regras para cada arquivo | URLs internas retornam 403/404 |
| Bind do app em 127.0.0.1 e MySQL sem porta publicada | Desenvolvimento local; alternativa de expor à rede requer revisão | Acesso remoto não preparado |
| .env.local e senhas aleatórias | Preservar .env preexistente inválido; alternativa seria sobrescrevê-lo | Comandos sempre usam --env-file .env.local |
| Código montado somente leitura e volume app_vendor | Reduz escrita pelo servidor; alternativa de montagem gravável desnecessária | Composer atualiza autoload no volume; mudanças exigem dump-autoload |
| Bootstrap 5.3.9 local | Página não depende de CDN em execução; alternativa CDN exige acesso externo | CSS e licença versionáveis |
| Healthchecks com consulta autenticada e HTTP/PDO | Verifica prontidão real; alternativa mysqladmin ping é menos específica | Banco indisponível torna o app unhealthy e retorna 503 |
| Configuração local de cookies e Secure em HTTPS/produção | Compatibilidade HTTP local; Secure global impediria cookies locais | Futura autenticação deve aplicar a regra em todo ponto de entrada |
| SQL apenas placeholder | Não antecipar modelagem sem PRD aprovado | Banco sem tabelas de negócio |

AF.pdf é a fonte primária, com RF01–RF05 e RS01–RS10 preservados. Os materiais consultados de planejamento, plano de implementação e banco reforçam entregas incrementais, rastreabilidade e testes. docs/CONTEXTO.md permanece preservado como proposta, sem aprovação presumida.

Ajuste de execução: as portas 8080/8081 já estavam ocupadas. O arquivo local gerado utiliza 8082 sem modificar os serviços existentes; compose e exemplo preservam o padrão 8080. O ponto de montagem vendor deve existir antes da inicialização.

## Migração organizacional — 30/11/2026

O roadmap vigente passa a ter quatro fases em [PLANEJAMENTO.md](agents/PLANEJAMENTO.md). O registro acima é histórico e permanece intacto.

| Decisão | Justificativa / alternativa | Consequência |
|---|---|---|
| Páginas PHP e componentes compartilhados | Monólito proporcional ao MVP; alternativa de camadas fixas adicionaria arquivos sem uso | Removidas somente reservas vazias comprovadas; código funcional e autoload preservados |
| Documentos com responsabilidades próprias e links | Evitar repetir requisitos/backlog/arquitetura | PRD e detalhamentos ainda pendentes são explicitados; nenhuma aprovação presumida |
| Duas skills locais concisas | Orientar interface e regras de negócio sem copiar todo o PRD | Skills básicas prontas, revisão contra PRD consolidado pendente |
| Testes proporcionais à mudança | Não houve alteração de executáveis, infraestrutura ou dependências | Validar referências, skills, remoções e integridade; não reconstruir nem repetir bateria Docker |
| Preservar testes/ e demais reservas úteis | Estrutura existente não obriga ferramentas adicionais | Unit/Integration/E2E são opcionais, sem dependência de PHPUnit/Playwright |

Menu dinâmico mantido por instrução da migração; não foi atribuído ao AF.pdf. Propostas históricas em CONTEXTO.md não ampliam o MVP automaticamente. Nenhum arquivo com conteúdo funcional, material original, credencial ou volume foi removido/alterado. A porta local permanece 8082.

## Fase 01 — planejamento técnico concluído; aprovação humana pendente

REV01 considerada concluída por informação expressa do usuário; esta execução detalhou apenas as pendências, sem reabrir a arquitetura. O AF.pdf foi a fonte dos requisitos; as análises metodológicas anteriores foram reaproveitadas. Não foram alterados código, banco, infraestrutura, porta 8082, credenciais, skills, fontes ou evidências anteriores.

As regras expressas do professor permanecem obrigatórias. As escolhas abaixo são propostas técnicas para aprovação junto ao [PRD](PRD.md):

| Referência | Proposta e motivo | Alternativa / consequência |
|---|---|---|
| RN01 | Exclusão física com confirmação; menor escopo | Soft delete exigiria coluna e regras de filtro/restauração; não adotado |
| RN02 | Fluxo sequencial sem salto, retrocesso ou reabertura | AF.pdf mostra sequência, mas não detalha exceções; restringir deixa critério verificável |
| RN03 | Uma resposta editável em qualquer status; resolução não exige resposta | Histórico múltiplo ou resposta obrigatória na resolução seriam regras adicionais |
| RN04 | Administrador atende/exclui, sem criar chamado nem editar conteúdo do funcionário | Ampliação de operações administrativas não necessária ao AF.pdf |
| RN05 | E-mail normalizado/único; sem gestão de usuários | Evita duplicação por caixa; política específica não explicitada pelo professor |
| RN06 | Limites do PRD e seed CLI idempotente sem redefinir senhas | Limites são técnicos; ambiente fictício existente é preservado, sem reset automático |
| Modelo | INT UNSIGNED, ENUM, TEXT, FK RESTRICT, índices mínimos, timestamps UTC apresentados em São Paulo | IDs maiores, tabelas de domínio, cascata e histórico acrescentariam custo sem necessidade; modelo detalhado na arquitetura |
| Apresentação | Bootstrap local, sidebar responsiva e padrões institucionais do DESIGN | Sem nova dependência, efeitos ou identidade elaborada; revisão visual ainda não executada |

Aprovação solicitada ao fim da Fase 01 abrange RN01–RN06, modelo, contratos de rotas/respostas, limites de entrada e proposta visual. Não representa flexibilização de RF/RS nem autorização automática para publicação. Nenhum requisito obrigatório sem cobertura documental identificado. Implementação e execução dos testes permanecem pendentes da Fase 02/03.

Limitação documental observada: o antigo docs/prompts/02-migracao.md não está na árvore atual. Referências convertidas em registro histórico sem recriar o material; a solicitação vigente 01-planejamento.md e o AF.pdf estão disponíveis, sem lacuna nos requisitos obrigatórios.

## Fase 02 — implementação autorizada e concluída

A solicitação “Execute docs/prompts/02-implementacao.md” foi tomada como autorização para implementar B01–B06 e as decisões explicitamente autorizadas na seção 3 desse prompt: exclusão física, sequência sem reabertura/retrocesso, resposta única editável/opcional para resolução, administrador sem abertura/edição de conteúdo, cadastro funcionário, normalização de e-mail, modelo users/tickets e interface institucional simples. Isso encerra a pendência de transição da Fase 01 para a implementação; não autoriza B07/Fase 03. Não houve mudança de requisito ou necessidade de reescrever o PRD.

Decisões de implementação: helpers em um bootstrap e consultas/funções compartilhadas, sem novas camadas; layout/formulários compartilhados; navegação responsiva nativa com details/summary, sem dependência JavaScript adicional. Composer/autoload existentes mantidos; novos arquivos de funções são incluídos explicitamente. Conexão usa UTC e MYSQL_ATTR_FOUND_ROWS para distinguir UPDATE permitido sem mudança de conteúdo de ausência de registro elegível, preservando o predicado de propriedade/status.

Schema aplicado explicitamente à base observada sem tabelas, com CREATE TABLE IF NOT EXISTS; nenhum volume/dado anterior removido. Credenciais fictícias aleatórias em .env.demo.json, enviadas por stdin ao seed, sem alterar Compose ou credenciais de banco. Reexecução verifica conta/perfil/senha, não redefine usuários nem recria chamados excluídos. Alternativa de senhas fixas no seed foi descartada para evitar credenciais no fonte.

Validação encontrou retorno HTTP 200 em formulário inválido porque o status era definido após iniciar HTML; corrigido para 422 antes da renderização. O teste também foi corrigido para esperar 302 na entrada que redireciona por sessão; fluxos completos passaram após os ajustes. Sem rebuild, instalação, commit ou push; auditoria final e revisão visual em navegador ainda pendentes.

## Fase 03 — auditoria e preparação da entrega

Execução autorizada pelo envio de docs/prompts/03-auditoria-entrega.md. Diagnóstico estático concluído antes de qualquer modificação da aplicação: nenhuma vulnerabilidade concreta identificada; TS01–TS12 passaram. Não foram inventadas falhas ou feitas refatorações de segurança sem evidência. Registros originais preservados por comparação integral de fingerprint, incluindo limpeza dos registros temporários.

V01 (visual, baixa): a regra overflow-wrap global fragmentava palavras em colunas curtas. Aceita a recomendação de largura mínima/nowrap para dados e cabeçalhos, preservando quebra em títulos e rolagem interna no móvel. Alternativa de remover colunas rejeitada porque ocultaria informação útil. CSS alterado pontualmente e retestado em Chromium desktop/móvel; sem redesenho, frameworks ou infraestrutura novos. Detalhes e imagens em ../TESTES.md e evidências locais.

Chromium foi encontrado no cache local e utilizado com perfil efêmero sem dados pessoais; a ausência de executável no PATH não foi tratada como prova de inexistência. Impeccable não foi encontrado entre comando/skills/ferramentas disponíveis; não instalar nem simular comandos. Sua revisão específica fica pendente, embora revisão em navegador e refinamento pontual estejam realizados. Encerramento integral da etapa com essa ferramenta não é declarado.

Não foi criada nova sequência de commits: os quatro commits existentes são temáticos e retrospectivos, conforme PROMPTS.md, sem datas artificiais. Nenhum push ou publicação; entrega ao professor e revisão das respostas pelo aluno não confirmadas.

Conferência final de integridade: infraestrutura, credenciais, skills e AF.pdf idênticos ao início. Sete fontes auxiliares de docs/source presentes no snapshot inicial estão ausentes ao final; não houve comando desta execução para removê-las e não foram recriadas. Preservação desses sete arquivos não pode ser confirmada; verificar a alteração externa antes de concluir essa obrigação. Segredos permanecem ignorados, .env.example rastreado, sem senhas locais nos candidatos. Entregáveis locais e oito capturas presentes; git diff --check sem erros, sem staging/novos commits.

## REV02 — sanitização dos arquivos atuais e diagnóstico do histórico

Valores pessoais não são reproduzidos neste registro. Esta revisão preserva conteúdo técnico, resultados dos 12 testes e evidências anteriores; não reinterpreta sanitização como novo resultado funcional.

| Categoria | Quantidade | Local | Tratamento / estado |
|---|---|---|---|
| Caminho pessoal no conteúdo atual | 4 ocorrências / 4 arquivos | docs/prompts/01-planejamento.md, 02-implementacao.md, 03-auditoria-entrega.md e historico/REV01-simplificacao-arquitetural.md | Referência portátil e nota de sanitização; originais em backup privado ignorado |
| Caminho pessoal no histórico | 4 blobs / 4 arquivos | Commit 481e14e, mesmos prompts | Permanece no histórico; não publicável antes de tratar |
| Nome/e-mail de autor e committer | 4 commits (8 pares de identidade) | 4e283b7, cb0dd96, f53105d, 481e14e | Auditados; alteração depende de identidade pública escolhida e autorização |
| Identidade Git configurada | 1 configuração efetiva | Configuração local/global efetiva | E-mail pessoal detectado; não alterado e não reproduzido |
| Senhas/chaves reais expostas | 0 identificadas | Arquivos publicáveis, 55 blobs e metadados examinados | Sem indicação de rotação; arquivos locais de credenciais preservados/ignorados |
| Dados visíveis/metadados pessoais em capturas | 0 achados / 8 imagens verificadas | docs/evidencias/*.png | Somente dados fictícios; chunks IHDR/IDAT/IEND, sem EXIF/XMP/texto; arquivos intactos |
| Materiais privados da disciplina | 1 PDF presente | docs/source/ | Ignorado/excluído da imagem; metadados privados preservados localmente, sem publicar ou alterar original |

Metodologia: padrões genéricos de caminhos Windows/Linux/WSL, e-mails, IPs não locais, telefones, identificadores acadêmicos, URLs, chaves/tokens e comparação com identidades/segredos locais sem imprimir valores; revisão contextual de falsos positivos e exemplos técnicos. URLs encontradas eram técnicas públicas ou localhost; endereços example.test são fictícios e preservados. Um padrão de senha incorreta no teste é dado fictício, não credencial real. Não se dependeu só de nomes previamente conhecidos.

Git: 95 objetos examinados (55 blobs, 36 trees, 4 commits), zero objetos inacessíveis reportados; uma branch main, sem tags, stashes ou remotos. Mensagens dos quatro commits são genéricas. A revisão cobriu histórico/identidades sem imprimir conteúdo sensível, alterar configuração, reescrever refs, executar reset/rebase/filter-repo ou limpar reflogs/objetos. Nenhum arquivo ignorado já rastreado foi identificado.

Estratégia proposta, **não executada**: escolher nome público e endereço noreply real fornecido pelo GitHub; preservar backup privado do Git e das alterações não commitadas; regravar os mesmos quatro commits, substituindo os campos autor/committer e os quatro caminhos, mantendo temas, relações pai-filho, versões técnicas e timestamps originais. Os hashes mudarão. Manter trabalhos posteriores de auditoria/REV02 como alterações posteriores, sem fabricar versões antigas. Só executar após autorização específica para reescrita e definição da identidade pública; não inventar endereço noreply. A configuração efetiva para commits futuros também depende dessa escolha, sem mudança automática nesta revisão.

Ignorados adicionados: IDE, SO, Zone.Identifier, caches Python, sessões, capturas HAR, arquivos compactados/backups e chaves locais. Preservados .env.example, configurações reproduzíveis e caminhos internos necessários do container; banco/volumes/porta 8082 não acessados ou alterados nesta revisão. Reorganização paralela de documentos em docs/agents mantida; corrigidos links para os destinos existentes, inclusive nas skills, sem alterar suas instruções técnicas.

Estado: **arquivos atuais sanitizados nos padrões examinados; histórico não sanitizado; repositório ainda não pronto para publicação**. Acesso público permanece bloqueado pela pendência de histórico/identidade. Não identificada credencial real que demande revogação/rotação; isto não equivale a garantia absoluta. Não houve commit, push ou envio externo.

## Autorização posterior e situação vigente do histórico

O desenvolvedor autorizou especificamente a sanitização dos caminhos nos commits anteriores e, depois, o commit/envio ao origin. A configuração existente já usa identidade pública/noreply e foi mantida. A pendência impeditiva descrita na REV02 é um registro do diagnóstico anterior; foi tratada para a referência main, sem expor valores pessoais.

Operação: backup privado completo do Git, índice temporário, substituição apenas de caminhos em quatro prompts e regravação das árvores/parents afetados. Mensagens, campos autor/committer e datas originais preservados byte a byte; nenhum conteúdo técnico histórico inventado. Mapeamento: 23d8ed3 → 6a6fe18 e fdf1d5a → 84efedc; os três commits anteriores permaneceram iguais. O worktree foi conferido antes/depois e permaneceu intacto.

A consulta ao origin não encontrou refs existentes; envio normal de main autorizado, sem force push, tags, backup refs ou espelhamento. Backups/objetos antigos continuam privados localmente e não devem ser publicados como arquivos. Artefatos Codex, incluindo AGENTS.md, excluídos do conjunto atual conforme solicitação do desenvolvedor; referências documentais foram ajustadas sem mudar regras do sistema. Não houve revogação/rotação de credenciais nem alteração de banco/infraestrutura.
