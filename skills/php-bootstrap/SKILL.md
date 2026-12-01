---
name: php-bootstrap
description: Criar ou revisar páginas PHP e componentes Bootstrap do HelpDesk durante a fase autorizada, incluindo formulários, navegação por perfil e feedback acessível.
---

# PHP e Bootstrap no HelpDesk

Consulte AGENTS.md (instruções locais opcionais, não versionadas), o [PRD](../../docs/PRD.md) e os [padrões visuais](../../docs/agents/DESIGN.md) pertinentes. Se a tarefa depender de requisitos ainda pendentes, não trate este arquivo como aprovação do planejamento ou autorização de implementação.

- Renderize páginas PHP em public/; mantenha componentes compartilhados fora do DocumentRoot em templates/components/. Preserve o Bootstrap local; não adicione frameworks ou dependências sem necessidade.
- Use HTML semântico, labels associados, navegação por teclado, foco visível, layout responsivo e feedback textual que não dependa só de cores. Preserve valores válidos após erro sem reapresentar senhas.
- Escape conteúdo dinâmico no contexto de saída; para texto/atributos HTML use htmlspecialchars com ENT_QUOTES | ENT_SUBSTITUTE e UTF-8. Validação no navegador complementa a do servidor.
- Menu dinâmico usa o perfil da sessão validada; não derive permissões de campos do cliente. Verificações de acesso pertencem ao servidor, conforme a [skill helpdesk](../helpdesk/SKILL.md).
- Nos formulários de alteração, integre os controles definidos pelo PRD e SEGURANCA.md; não simule sucesso ou dados de painel.

Conclua a tarefa com verificação pontual HTTP/HTML e, quando disponível, navegador em tamanhos relevantes e teclado. Registre o que foi executado e os limites em [TESTES.md](../../docs/agents/TESTES.md); não declare revisão visual sem fazê-la.
