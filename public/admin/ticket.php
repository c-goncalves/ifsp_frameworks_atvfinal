<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('GET'); $user = require_user('administrador');
$ticket = get_ticket(ticket_id(), $user);
page_start('Atendimento do chamado');
echo '<p>Autor: <strong>' . e($ticket['autor']) . '</strong> · ' . e($ticket['autor_email']) . '</p>';
ticket_detail($ticket);
$next = ['pendente'=>'em_atendimento','em_atendimento'=>'resolvido'][$ticket['status']] ?? null;
if ($next): ?>
<form action="/admin/status.php" method="post" class="card card-body mt-4"><?= csrf_field() ?><input type="hidden" name="id" value="<?= (int)$ticket['id'] ?>"><input type="hidden" name="status_anterior" value="<?= e($ticket['status']) ?>"><input type="hidden" name="status" value="<?= e($next) ?>"><h2 class="h5">Próxima etapa</h2><p><?= e(STATUS_LABELS[$ticket['status']]) ?> → <?= e(STATUS_LABELS[$next]) ?></p><button type="submit" class="btn btn-primary align-self-start">Avançar para <?= e(STATUS_LABELS[$next]) ?></button></form>
<?php else: ?><p class="mt-3">Atendimento resolvido. Não há reabertura no MVP.</p><?php endif ?>
<section class="card card-body mt-4" aria-labelledby="resposta-title"><h2 id="resposta-title" class="h5">Registrar ou editar resposta</h2><form action="/admin/response.php" method="post"><?= csrf_field() ?><input type="hidden" name="id" value="<?= (int)$ticket['id'] ?>"><?php textarea_field('resposta', 'Resposta administrativa', $ticket['resposta'] ?? '', []); ?><button class="btn btn-primary" type="submit">Salvar resposta</button></form></section>
<?php delete_form($ticket, 'admin'); echo '<p class="mt-3"><a href="/admin/index.php">Voltar ao painel global</a></p>'; page_end();
