<?php

declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/vendor/autoload.php';
require_once dirname(__DIR__, 2) . '/templates/components/ui.php';

set_exception_handler(function (Throwable $e): void {
    error_log('HelpDesk: falha interna (' . get_class($e) . ').');
    abort_http(503, 'Serviço temporariamente indisponível. Tente novamente mais tarde.');
});
date_default_timezone_set(getenv('APP_TIMEZONE') ?: 'America/Sao_Paulo');
ini_set('session.use_strict_mode', '1');
ini_set('session.use_only_cookies', '1');
$secure = getenv('APP_ENV') === 'production' || parse_url(getenv('APP_URL') ?: '', PHP_URL_SCHEME) === 'https';
session_name('helpdesk_session');
session_set_cookie_params(['lifetime' => 0, 'path' => '/', 'secure' => $secure, 'httponly' => true, 'samesite' => 'Lax']);
session_start();
header('Content-Type: text/html; charset=UTF-8');
header('Cache-Control: no-store');

function db(): PDO {
    static $connection;
    return $connection ??= HelpDesk\Config\Database::connect();
}
function e(mixed $value): string {
    return htmlspecialchars((string)$value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}
function redirect(string $path): never {
    header('Location: ' . $path, true, $_SERVER['REQUEST_METHOD'] === 'POST' ? 303 : 302);
    exit;
}
function abort_http(int $status, string $message = ''): never {
    http_response_code($status);
    $messages = [403 => 'Operação não permitida.', 404 => 'Página ou chamado não encontrado.', 405 => 'Método não permitido.', 422 => 'Dados inválidos.'];
    page_start('Não foi possível concluir');
    echo '<div class="alert alert-danger" role="alert">' . e($message ?: ($messages[$status] ?? 'Erro interno.')) . '</div><a href="/">Voltar ao início</a>';
    page_end(); exit;
}
function methods(string ...$allowed): void {
    if (!in_array($_SERVER['REQUEST_METHOD'], $allowed, true)) {
        header('Allow: ' . implode(', ', $allowed)); abort_http(405);
    }
}
function input(string $name): string {
    $value = $_POST[$name] ?? '';
    if (!is_string($value) || !mb_check_encoding($value, 'UTF-8')) { abort_http(422); }
    return $value;
}
function current_user(): ?array {
    static $loaded = false, $user = null;
    if (!$loaded) {
        $loaded = true;
        if (isset($_SESSION['user_id'])) {
            $query = db()->prepare('SELECT id,nome,email,perfil FROM users WHERE id = ?');
            $query->execute([$_SESSION['user_id']]);
            $user = $query->fetch() ?: null;
            if (!$user) { unset($_SESSION['user_id']); }
        }
        $GLOBALS['auth_user'] = $user;
    }
    return $user;
}
function home(array $user): string {
    return $user['perfil'] === 'administrador' ? '/admin/index.php' : '/employee/index.php';
}
function require_user(string $role): array {
    $user = current_user();
    if (!$user) { redirect('/auth/login.php'); }
    if ($user['perfil'] !== $role) { abort_http(403); }
    return $user;
}
function guest(): void {
    if ($user = current_user()) { redirect(home($user)); }
}
function csrf_token(): string {
    return $_SESSION['csrf'] ??= bin2hex(random_bytes(32));
}
function csrf_field(): string {
    return '<input type="hidden" name="csrf" value="' . e(csrf_token()) . '">';
}
function check_csrf(): void {
    if (!isset($_SESSION['csrf']) || !hash_equals($_SESSION['csrf'], input('csrf'))) { abort_http(403, 'Formulário expirado ou inválido. Recarregue a página e tente novamente.'); }
}
function ticket_id(): int {
    $value = $_SERVER['REQUEST_METHOD'] === 'POST' ? input('id') : ($_GET['id'] ?? '');
    if (!is_string($value) || !ctype_digit($value) || (int)$value < 1 || strlen($value) > 10 || (int)$value > 4294967295) { abort_http(422); }
    return (int)$value;
}
function text_valid(string $value, int $min, int $max): bool {
    $length = mb_strlen($value, 'UTF-8');
    return $length >= $min && $length <= $max;
}
function flash(string $message): void { $_SESSION['flash'] = $message; }
function email_normalize(string $email): string { return strtolower(trim($email)); }
function display_date(string $date): string {
    return (new DateTimeImmutable($date, new DateTimeZone('UTC')))->setTimezone(new DateTimeZone('America/Sao_Paulo'))->format('d/m/Y H:i');
}
