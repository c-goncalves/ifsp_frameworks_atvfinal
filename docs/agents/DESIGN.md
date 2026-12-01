# Padrões visuais — proposta consolidada

Bootstrap 5 já disponível localmente; PHP renderiza HTML semântico, CSS e JavaScript nativos. A página atual é temporária, não um dashboard definitivo.

Padrões de componentes, formulários, estados e navegação definidos abaixo para implementar na Fase 02. As instruções de implementação ficam na [skill php-bootstrap](../../skills/php-bootstrap/SKILL.md), alinhadas ao [PRD](../PRD.md).

Não há identidade visual definitiva aprovada nem revisão visual concluída. Revisão com Impeccable prevista somente para a Fase 03; disponibilidade e acesso à ferramenta serão verificados nessa etapa, sem instalação nesta migração.

## Direção e composição

Interface institucional clara, limpa e orientada ao atendimento. Bootstrap existente, fonte de sistema, fundo claro, cartões brancos, texto escuro e azul Bootstrap como ação principal; exclusão em estilo danger com confirmação textual. Sem animações, efeitos decorativos, biblioteca de ícones ou identidade complexa. O conjunto é proposta técnica pendente de aprovação, não visual já validado.

Desktop: sidebar à esquerda com nome HelpDesk, identificação do perfil e links pertinentes; conteúdo principal com título único h1 e ação primária. Em tela estreita: navegação colapsável com controle acessível, sem ocultar a única forma de sair; lista de links ainda funcional sem JavaScript. Não usar handlers inline incompatíveis com a CSP. Sidebar e mensagens são componentes compartilhados, sem framework adicional.

Funcionário: Meu painel e Meus chamados na mesma página, Abrir chamado e Sair. Administrador: Painel global e Chamados na mesma página, Sair. Detalhes e ações disponíveis na listagem conforme perfil/status; acesso direto permanece verificado pelo servidor.

## Telas e estados

| Elemento | Padrão |
|---|---|
| Login/cadastro | Formulário central, labels visíveis, instruções de senha, autocomplete apropriado; não reapresentar senha nem incluir seletor de perfil |
| Dashboard | Três cartões de contagem por status, derivados do banco; zero é valor válido, falha de consulta mostra erro genérico, nunca zero simulado |
| Lista | Título, categoria, prioridade, status, abertura e ação de detalhe; administrador também vê autor. Tabela com caption/cabeçalhos e contêiner responsivo, sem cortar ações no celular |
| Detalhe | Dados do chamado como texto escapado, autor quando autorizado, resposta e ações do perfil/status; descrição multilinha legível |
| Formulário de chamado | Labels e limites do PRD; categoria/prioridade por select; manter valores não sensíveis válidos após erro; funcionário não recebe campos de status/resposta/autor |
| Atendimento | Status atual e próxima transição permitida explícitos; resposta em textarea; ações de salvar separadas para não alterar dados acidentalmente |
| Exclusão | Confirmação com título do chamado e aviso de remoção definitiva; cancelar preserva tudo; envio somente POST/CSRF |
| Vazio | Explicar ausência de chamados; funcionário recebe link para criar. Sem dados ilustrativos no painel real |
| Erro/sucesso | Mensagem textual curta; erros de campos associados por aria-describedby/aria-invalid e resumo; falha interna sem SQL, stack trace ou credenciais; confirmação após redirect |
| Acesso negado/inexistente | Páginas 403/404 genéricas com navegação segura; não confirmar existência de registro alheio |

## Semântica visual e acessibilidade

Prioridade baixa: badge secondary; média: warning com texto escuro; alta: danger. Status pendente: warning com texto escuro; em atendimento: primary; resolvido: success. Sempre escrever rótulo completo, sem depender só da cor. Usar variantes Bootstrap de contraste adequado e conferir combinações reais na revisão visual, sem declarar contraste validado nesta fase.

Navegação por Tab/Shift+Tab, foco visível, botões com nomes claros, main/nav com identificação e link para pular ao conteúdo. Não usar placeholders como único label. Mensagens informativas em role=status e erros relevantes em role=alert, sem interromper repetidamente a leitura. Alvos de toque confortáveis e formulários utilizáveis com zoom; revisão proposta em 360px, 768px e desktop, incluindo teclado. Não esconder dados essenciais para caber na tela.

Critérios F08 e revisão manual ficam em [TESTES.md](TESTES.md). Não há mockup, CSS novo ou revisão de navegador realizada nesta fase; Impeccable permanece previsto para a Fase 03.

## Refinamento verificado na Fase 03

V01: manter títulos com quebra e todas as colunas, mas evitar fragmentação de palavras nos demais dados/cabeçalhos. Tabela com largura mínima e rolagem contida no móvel; sem ocultar autor/status/ações para caber. Recomendação aceita por legibilidade e preservação de informação. Mudança pontual em style.css, inspecionada em capturas e retestada em Chromium 1366/360, com menu por Enter e foco por Tab. Sem redesenho nem dependência adicional. Impeccable indisponível: não atribuir essa revisão à ferramenta. Não há certificação completa de acessibilidade.
