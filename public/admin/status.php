<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('POST'); $user = require_user('administrador'); check_csrf();
$id = ticket_id(); $ticket = get_ticket($id, $user);
$next = ['pendente'=>'em_atendimento','em_atendimento'=>'resolvido'][$ticket['status']] ?? null;
if (!$next || input('status') !== $next || input('status_anterior') !== $ticket['status']) { abort_http(422, 'Transição inválida ou chamado já atualizado.'); }
$query = db()->prepare('UPDATE tickets SET status=? WHERE id=? AND status=?');
$query->execute([$next,$id,$ticket['status']]);
if ($query->rowCount() !== 1) { abort_http(422, 'O status foi alterado. Recarregue o chamado.'); }
flash('Status atualizado.'); redirect('/admin/ticket.php?id=' . $id);
