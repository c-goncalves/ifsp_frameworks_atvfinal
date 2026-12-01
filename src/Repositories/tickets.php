<?php

declare(strict_types=1);

const STATUS_LABELS = ['pendente' => 'Pendente', 'em_atendimento' => 'Em atendimento', 'resolvido' => 'Resolvido'];
const PRIORITY_LABELS = ['baixa' => 'Baixa', 'media' => 'Média', 'alta' => 'Alta'];
const CATEGORY_LABELS = ['hardware' => 'Hardware', 'software' => 'Software', 'rede' => 'Rede', 'outros' => 'Outros'];

function get_ticket(int $id, array $user, bool $editable = false): array {
    $sql = 'SELECT t.*, u.nome AS autor, u.email AS autor_email FROM tickets t JOIN users u ON u.id=t.user_id WHERE t.id=?';
    $args = [$id];
    if ($user['perfil'] === 'funcionario') { $sql .= ' AND t.user_id=?'; $args[] = $user['id']; }
    $query = db()->prepare($sql); $query->execute($args);
    $ticket = $query->fetch();
    if (!$ticket) { abort_http(404); }
    if ($editable && $ticket['status'] !== 'pendente') { abort_http(403); }
    return $ticket;
}
function ticket_values(): array {
    $values = ['titulo' => trim(input('titulo')), 'descricao' => trim(input('descricao')), 'categoria' => input('categoria'), 'prioridade' => input('prioridade')];
    $errors = [];
    if (!text_valid($values['titulo'], 3, 150)) { $errors['titulo'] = 'Informe um título com 3 a 150 caracteres.'; }
    if (!text_valid($values['descricao'], 10, 10000)) { $errors['descricao'] = 'Informe uma descrição com 10 a 10000 caracteres.'; }
    if (!isset(CATEGORY_LABELS[$values['categoria']])) { $errors['categoria'] = 'Selecione uma categoria válida.'; }
    if (!isset(PRIORITY_LABELS[$values['prioridade']])) { $errors['prioridade'] = 'Selecione uma prioridade válida.'; }
    return [$values, $errors];
}
function dashboard_data(array $user): array {
    $where = $user['perfil'] === 'funcionario' ? ' WHERE t.user_id=?' : '';
    $args = $where ? [$user['id']] : [];
    $query = db()->prepare('SELECT t.*,u.nome AS autor FROM tickets t JOIN users u ON u.id=t.user_id' . $where . ' ORDER BY t.created_at DESC,t.id DESC');
    $query->execute($args); $tickets = $query->fetchAll();
    $query = db()->prepare('SELECT t.status,COUNT(*) AS total FROM tickets t' . $where . ' GROUP BY t.status');
    $query->execute($args); $counts = array_fill_keys(array_keys(STATUS_LABELS), 0);
    foreach ($query as $row) { $counts[$row['status']] = (int)$row['total']; }
    return [$tickets, $counts];
}
