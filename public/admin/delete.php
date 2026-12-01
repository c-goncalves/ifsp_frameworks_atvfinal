<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('POST'); $user = require_user('administrador'); check_csrf();
$id = ticket_id(); get_ticket($id, $user);
if (input('confirmar') !== 'sim') { abort_http(422, 'Confirme a exclusão antes de continuar.'); }
$query=db()->prepare('DELETE FROM tickets WHERE id=?'); $query->execute([$id]);
if ($query->rowCount() !== 1) { abort_http(404); }
flash('Chamado excluído.'); redirect('/admin/index.php');
