<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('GET', 'POST'); $user = require_user('funcionario');
if ($_SERVER['REQUEST_METHOD'] === 'POST') { check_csrf(); }
$id = ticket_id(); $ticket = get_ticket($id, $user, true); $values = $ticket; $errors = [];
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    [$values, $errors] = ticket_values();
    if (!$errors) {
        $query = db()->prepare("UPDATE tickets SET titulo=?,descricao=?,categoria=?,prioridade=? WHERE id=? AND user_id=? AND status='pendente'");
        $query->execute([$values['titulo'],$values['descricao'],$values['categoria'],$values['prioridade'],$id,$user['id']]);
        if ($query->rowCount() !== 1) { abort_http(403, 'O chamado mudou e não pode mais ser editado.'); }
        flash('Chamado atualizado.'); redirect('/employee/ticket.php?id=' . $id);
    }
}
if ($errors) { http_response_code(422); }
page_start('Editar chamado'); form_errors($errors); ticket_form($values, $errors, $id); page_end();
