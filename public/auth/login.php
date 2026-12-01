<?php

declare(strict_types=1);
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
methods('GET', 'POST'); guest();
$errors = []; $email = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    check_csrf();
    $email = email_normalize(input('email')); $password = input('login_senha');
    $query = db()->prepare('SELECT id,password_hash FROM users WHERE email=?');
    $query->execute([$email]); $user = $query->fetch();
    // Hash de comparação para reduzir diferença de tempo quando o e-mail não existe.
    $hash = $user['password_hash'] ?? '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2uheWG/igi.';
    $valid = password_verify($password, $hash);
    if (!$user || !$valid || strlen($password) > 64 || str_contains($password, "\0")) {
        $errors['email'] = 'E-mail ou senha inválidos.';
    } else {
        $_SESSION = [];
        session_regenerate_id(true);
        $_SESSION['user_id'] = (int)$user['id'];
        csrf_token();
        flash('Acesso realizado com sucesso.');
        redirect('/');
    }
}
if ($errors) { http_response_code(422); }
page_start('Entrar'); form_errors($errors);
?><form method="post" class="card card-body"><?= csrf_field() ?><?php
field('email', 'E-mail', $email, $errors, 'email', 254);
field('login_senha', 'Senha', '', $errors, 'password', 64);
?><button class="btn btn-primary" type="submit">Entrar</button></form><p class="mt-3">Precisa solicitar suporte? <a href="/auth/register.php">Cadastre-se</a>.</p><?php page_end();
