<?php

declare(strict_types=1);

function page_start(string $title): void {
    $user = $GLOBALS['auth_user'] ?? null;
    ?><!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title><?= e($title) ?> — HelpDesk</title><link rel="stylesheet" href="/assets/css/bootstrap.min.css"><link rel="stylesheet" href="/assets/css/style.css"></head><body><a class="visually-hidden-focusable skip-link" href="#conteudo">Pular para o conteúdo</a><div class="app-shell">
    <?php if ($user): ?><details class="sidebar" open><summary>Menu HelpDesk</summary><nav aria-label="Navegação principal"><a class="brand" href="<?= e(home($user)) ?>">HelpDesk</a><p class="small">Suporte técnico interno</p><p><?= e($user['nome']) ?><br><span class="badge text-bg-light"><?= $user['perfil'] === 'administrador' ? 'Administrador' : 'Funcionário' ?></span></p><a class="nav-link" href="<?= e(home($user)) ?>">Painel e chamados</a><?php if ($user['perfil'] === 'funcionario'): ?><a class="nav-link" href="/employee/create.php">Abrir chamado</a><?php endif ?><form action="/auth/logout.php" method="post" class="mt-4"><?= csrf_field() ?><button class="btn btn-outline-light" type="submit">Sair</button></form></nav></details><?php endif ?>
    <main id="conteudo" class="main-content <?= $user ? '' : 'guest-content' ?>"><header class="mb-4"><p class="text-secondary mb-1">HELPDESK · SUPORTE INTERNO</p><h1><?= e($title) ?></h1></header>
    <?php if (isset($_SESSION['flash'])): ?><div class="alert alert-success" role="status"><?= e($_SESSION['flash']) ?></div><?php unset($_SESSION['flash']); endif;
}
function page_end(): void { echo '</main></div></body></html>'; }
function form_errors(array $errors): void {
    if ($errors) {
        echo '<div class="alert alert-danger" role="alert"><p>Confira os dados informados.</p><ul class="mb-0">';
        foreach ($errors as $error) { echo '<li>' . e($error) . '</li>'; }
        echo '</ul></div>';
    }
}
function field(string $name, string $label, string $value = '', array $errors = [], string $type = 'text', int $max = 0, string $hint = ''): void {
    $error = $errors[$name] ?? '';
    $described = $error ? $name . '-error' : ($hint ? $name . '-hint' : '');
    ?><div class="mb-3"><label class="form-label" for="<?= e($name) ?>"><?= e($label) ?></label><input class="form-control <?= $error ? 'is-invalid' : '' ?>" id="<?= e($name) ?>" name="<?= e($name) ?>" type="<?= e($type) ?>" value="<?= e($value) ?>" required <?= $max ? 'maxlength="' . $max . '"' : '' ?> <?= $described ? 'aria-describedby="' . e($described) . '"' : '' ?> <?= $error ? 'aria-invalid="true"' : '' ?> autocomplete="<?= $type === 'password' ? (str_contains($name, 'login') ? 'current-password' : 'new-password') : ($type === 'email' ? 'email' : ($name === 'nome' ? 'name' : 'off')) ?>"><?php if ($hint): ?><div class="form-text" id="<?= e($name) ?>-hint"><?= e($hint) ?></div><?php endif ?><?php if ($error): ?><div class="invalid-feedback" id="<?= e($name) ?>-error"><?= e($error) ?></div><?php endif ?></div><?php
}
function textarea_field(string $name, string $label, string $value, array $errors): void {
    $error = $errors[$name] ?? '';
    ?><div class="mb-3"><label class="form-label" for="<?= e($name) ?>"><?= e($label) ?></label><textarea class="form-control <?= $error ? 'is-invalid' : '' ?>" id="<?= e($name) ?>" name="<?= e($name) ?>" rows="6" maxlength="10000" required <?= $error ? 'aria-invalid="true" aria-describedby="' . e($name) . '-error"' : '' ?>><?= e($value) ?></textarea><?php if ($error): ?><div class="invalid-feedback" id="<?= e($name) ?>-error"><?= e($error) ?></div><?php endif ?></div><?php
}
function select_field(string $name, string $label, array $options, string $value, array $errors): void {
    $error = $errors[$name] ?? '';
    ?><div class="mb-3"><label class="form-label" for="<?= e($name) ?>"><?= e($label) ?></label><select class="form-select <?= $error ? 'is-invalid' : '' ?>" id="<?= e($name) ?>" name="<?= e($name) ?>" required <?= $error ? 'aria-invalid="true" aria-describedby="' . e($name) . '-error"' : '' ?>><option value="">Selecione</option><?php foreach ($options as $key => $text): ?><option value="<?= e($key) ?>" <?= $value === $key ? 'selected' : '' ?>><?= e($text) ?></option><?php endforeach ?></select><?php if ($error): ?><div class="invalid-feedback" id="<?= e($name) ?>-error"><?= e($error) ?></div><?php endif ?></div><?php
}
function badge(string $value, bool $priority = false): string {
    $styles = ['pendente'=>'warning','em_atendimento'=>'primary','resolvido'=>'success','baixa'=>'secondary','media'=>'warning','alta'=>'danger'];
    $labels = $priority ? PRIORITY_LABELS : STATUS_LABELS;
    return '<span class="badge text-bg-' . ($styles[$value] ?? 'secondary') . '">' . e($labels[$value] ?? $value) . '</span>';
}
function ticket_form(array $values, array $errors, ?int $id = null): void {
    ?><form method="post" class="card card-body form-card"><?= csrf_field() ?><?php if ($id): ?><input type="hidden" name="id" value="<?= $id ?>"><?php endif ?><?php
    field('titulo', 'Título', $values['titulo'] ?? '', $errors, 'text', 150, 'De 3 a 150 caracteres.');
    textarea_field('descricao', 'Descrição do problema', $values['descricao'] ?? '', $errors);
    select_field('categoria', 'Categoria', CATEGORY_LABELS, $values['categoria'] ?? '', $errors);
    select_field('prioridade', 'Prioridade', PRIORITY_LABELS, $values['prioridade'] ?? '', $errors);
    ?><div class="d-flex gap-2"><button type="submit" class="btn btn-primary">Salvar chamado</button><a class="btn btn-outline-secondary" href="/employee/index.php">Cancelar</a></div></form><?php
}
function delete_form(array $ticket, string $role): void {
    ?><details class="card card-body mt-4 border-danger"><summary class="text-danger">Excluir chamado</summary><p class="mt-3">Remoção definitiva de <strong><?= e($ticket['titulo']) ?></strong>.</p><form action="/<?= e($role) ?>/delete.php" method="post"><?= csrf_field() ?><input type="hidden" name="id" value="<?= (int)$ticket['id'] ?>"><div class="form-check mb-3"><input id="confirmar" class="form-check-input" type="checkbox" name="confirmar" value="sim" required><label class="form-check-label" for="confirmar">Confirmo a exclusão definitiva deste chamado.</label></div><button class="btn btn-danger" type="submit">Excluir definitivamente</button> <a class="btn btn-outline-secondary" href="/<?= e($role) ?>/ticket.php?id=<?= (int)$ticket['id'] ?>">Cancelar</a></form></details><?php
}
function ticket_detail(array $ticket): void {
    ?><article class="card card-body"><h2 class="h4"><?= e($ticket['titulo']) ?></h2><dl class="row mt-3"><dt class="col-sm-3">Categoria</dt><dd class="col-sm-9"><?= e(CATEGORY_LABELS[$ticket['categoria']]) ?></dd><dt class="col-sm-3">Prioridade</dt><dd class="col-sm-9"><?= badge($ticket['prioridade'], true) ?></dd><dt class="col-sm-3">Status</dt><dd class="col-sm-9"><?= badge($ticket['status']) ?></dd><dt class="col-sm-3">Abertura</dt><dd class="col-sm-9"><?= e(display_date($ticket['created_at'])) ?></dd><dt class="col-sm-3">Atualização</dt><dd class="col-sm-9"><?= e(display_date($ticket['updated_at'])) ?></dd></dl><h3 class="h6">Descrição</h3><p class="pre-wrap"><?= e($ticket['descricao']) ?></p><h3 class="h6">Resposta administrativa</h3><p class="pre-wrap"><?= e($ticket['resposta'] ?? 'Ainda não há resposta.') ?></p></article><?php
}
function dashboard(array $user): void {
    [$tickets, $counts] = dashboard_data($user);
    $admin = $user['perfil'] === 'administrador'; $role = $admin ? 'admin' : 'employee';
    page_start($admin ? 'Painel global' : 'Meus chamados');
    ?><section aria-label="Indicadores por status" class="row g-3 mb-4"><?php foreach (STATUS_LABELS as $key=>$label): ?><div class="col-md-4"><div class="card card-body"><h2 class="h6"><?= e($label) ?></h2><p class="display-6 mb-0" data-status="<?= e($key) ?>"><?= $counts[$key] ?></p></div></div><?php endforeach ?></section><section aria-labelledby="lista-title"><div class="d-flex justify-content-between gap-2 align-items-center mb-3"><h2 id="lista-title" class="h4">Chamados</h2><?php if (!$admin): ?><a class="btn btn-primary" href="/employee/create.php">Abrir chamado</a><?php endif ?></div><?php if (!$tickets): ?><div class="alert alert-info" role="status">Nenhum chamado encontrado. <?= $admin ? 'Os chamados aparecerão aqui quando forem abertos.' : 'Use Abrir chamado para solicitar suporte.' ?></div><?php else: ?><div class="table-responsive bg-white border rounded"><table class="table align-middle mb-0"><caption class="px-3"><?= $admin ? 'Todos os chamados e seus autores' : 'Seus chamados de suporte' ?></caption><thead><tr><th scope="col">Título</th><?php if ($admin): ?><th scope="col">Autor</th><?php endif ?><th scope="col">Categoria</th><th scope="col">Prioridade</th><th scope="col">Status</th><th scope="col">Abertura</th><th scope="col">Ação</th></tr></thead><tbody><?php foreach ($tickets as $ticket): ?><tr data-ticket-id="<?= (int)$ticket['id'] ?>"><th scope="row"><?= e($ticket['titulo']) ?></th><?php if ($admin): ?><td><?= e($ticket['autor']) ?></td><?php endif ?><td><?= e(CATEGORY_LABELS[$ticket['categoria']]) ?></td><td><?= badge($ticket['prioridade'], true) ?></td><td><?= badge($ticket['status']) ?></td><td><?= e(display_date($ticket['created_at'])) ?></td><td><a href="/<?= $role ?>/ticket.php?id=<?= (int)$ticket['id'] ?>" aria-label="Detalhes: <?= e($ticket['titulo']) ?>">Detalhes</a></td></tr><?php endforeach ?></tbody></table></div><?php endif ?></section><?php page_end();
}
