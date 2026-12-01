<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('GET', 'POST'); $user = require_user('funcionario');
$values = []; $errors = [];
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    check_csrf(); [$values, $errors] = ticket_values();
    if (!$errors) {
        $query = db()->prepare("INSERT INTO tickets (user_id,titulo,descricao,categoria,prioridade,status,resposta) VALUES (?,?,?,?,?,'pendente',NULL)");
        $query->execute([$user['id'], $values['titulo'], $values['descricao'], $values['categoria'], $values['prioridade']]);
        $id = db()->lastInsertId(); flash('Chamado aberto com sucesso.');
        redirect('/employee/ticket.php?id=' . $id);
    }
}
if ($errors) { http_response_code(422); }
page_start('Abrir chamado'); form_errors($errors); ticket_form($values, $errors); page_end();
