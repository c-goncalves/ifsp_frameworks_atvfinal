<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('POST'); $user = require_user('funcionario'); check_csrf();
$id = ticket_id(); get_ticket($id, $user, true);
if (input('confirmar') !== 'sim') { abort_http(422, 'Confirme a exclusão antes de continuar.'); }
$query = db()->prepare("DELETE FROM tickets WHERE id=? AND user_id=? AND status='pendente'");
$query->execute([$id,$user['id']]);
if ($query->rowCount() !== 1) { abort_http(403, 'O chamado mudou e não pode mais ser excluído.'); }
flash('Chamado excluído.'); redirect('/employee/index.php');
