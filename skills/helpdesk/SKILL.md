---
name: helpdesk
description: Implementar ou revisar autenticação, permissões e operações de chamados do HelpDesk dentro do backlog e da fase autorizados.
---

# Regras do HelpDesk

Consulte AGENTS.md (instruções locais opcionais, não versionadas), [PRD](../../docs/PRD.md), [arquitetura](../../docs/ARQUITETURA.md) e [segurança](../../docs/agents/SEGURANCA.md) para o incremento solicitado. Esta skill não autoriza avançar de fase nem substitui o PRD aprovado. Preserve os identificadores RF01–RF05 e RS01–RS10.

- Use PHP nativo, sessões e PDO existentes. Centralize funções/classes apenas para evitar duplicação ou reforçar segurança; não force Controllers, Services ou outras camadas.
- Cadastro público fixa o perfil funcionário no servidor; administrador nasce do script autorizado. Hash/verificação de senha, regeneração no login e invalidação no logout devem seguir os critérios do PRD.
- Antes de consultar ou alterar registros, verifique sessão, perfil, propriedade e status no servidor. Funcionário opera apenas os próprios chamados e só edita/exclui pendentes; administrador atende e administra conforme o PRD. Restrinja consultas e alterações, inclusive identificadores manipulados e requisições diretas.
- Status inicial pendente; alteração pelo administrador, segundo o fluxo documentado. Não aceite do cliente autor, perfil ou permissões como fonte de confiança.
- Use SQL parametrizado, validação no servidor, CSRF nas alterações e escape de saída. Não confunda menu oculto com autorização.
- Dashboard usa dados reais do banco filtrados pelas permissões. Dados de desenvolvimento devem ser fictícios; preserve credenciais e volumes existentes.

Conclua cada incremento com cenários de sucesso e negativa pertinentes, usando HTTP e banco quando necessário. Registre evidência real em [TESTES.md](../../docs/agents/TESTES.md) e vínculos em [RASTREABILIDADE.md](../../docs/RASTREABILIDADE.md). A auditoria final deve executar os doze casos obrigatórios; ausência de execução permanece pendente.
