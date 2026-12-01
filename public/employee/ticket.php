<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('GET'); $user = require_user('funcionario');
$ticket = get_ticket(ticket_id(), $user);
page_start('Detalhes do chamado'); ticket_detail($ticket);
if ($ticket['status'] === 'pendente') {
    echo '<a class="btn btn-primary mt-3" href="/employee/edit.php?id=' . (int)$ticket['id'] . '">Editar chamado</a>';
    delete_form($ticket, 'employee');
} else { echo '<p class="mt-3 text-secondary">Este chamado está disponível apenas para consulta.</p>'; }
echo '<p class="mt-3"><a href="/employee/index.php">Voltar aos meus chamados</a></p>'; page_end();
