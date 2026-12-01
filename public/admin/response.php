<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('POST'); $user = require_user('administrador'); check_csrf();
$id = ticket_id(); $ticket = get_ticket($id, $user); $response = trim(input('resposta'));
if (!text_valid($response, 1, 10000)) {
    http_response_code(422);
    page_start('Revisar resposta'); $errors=['resposta'=>'Informe uma resposta com 1 a 10000 caracteres.']; form_errors($errors);
    echo '<form action="/admin/response.php" method="post" class="card card-body">' . csrf_field() . '<input type="hidden" name="id" value="' . $id . '">';
    textarea_field('resposta','Resposta administrativa',$response,$errors);
    echo '<button class="btn btn-primary" type="submit">Salvar resposta</button><a class="mt-3" href="/admin/ticket.php?id=' . $id . '">Cancelar</a></form>'; page_end(); exit;
}
$query = db()->prepare('UPDATE tickets SET resposta=? WHERE id=?'); $query->execute([$response,$id]);
if ($query->rowCount() !== 1) { abort_http(404); }
flash('Resposta salva.'); redirect('/admin/ticket.php?id=' . $id);
