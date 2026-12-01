<?php

declare(strict_types=1);
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
methods('GET', 'POST'); guest();
$errors = []; $name = ''; $email = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    check_csrf();
    $name = trim(input('nome')); $email = email_normalize(input('email'));
    $password = input('senha'); $confirmation = input('confirmacao');
    if (!text_valid($name, 2, 100)) { $errors['nome'] = 'Informe um nome com 2 a 100 caracteres.'; }
    if (strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL)) { $errors['email'] = 'Informe um e-mail válido de até 254 caracteres.'; }
    if (strlen($password) < 8 || strlen($password) > 64 || str_contains($password, "\0")) { $errors['senha'] = 'Use uma senha com 8 a 64 bytes, sem caractere nulo.'; }
    if ($password !== $confirmation) { $errors['confirmacao'] = 'A confirmação deve ser idêntica à senha.'; }
    if (!$errors) {
        try {
            $query = db()->prepare("INSERT INTO users (nome,email,password_hash,perfil) VALUES (?,?,?,'funcionario')");
            $query->execute([$name, $email, password_hash($password, PASSWORD_DEFAULT)]);
            flash('Cadastro concluído. Entre com suas credenciais.');
            redirect('/auth/login.php');
        } catch (PDOException $e) {
            if (($e->errorInfo[1] ?? null) !== 1062) { throw $e; }
            $errors['email'] = 'Este e-mail já está cadastrado.';
        }
    }
}
if ($errors) { http_response_code(422); }
page_start('Cadastrar funcionário'); form_errors($errors);
?><form method="post" class="card card-body"><?= csrf_field() ?><?php
field('nome', 'Nome', $name, $errors, 'text', 100);
field('email', 'E-mail', $email, $errors, 'email', 254);
field('senha', 'Senha', '', $errors, 'password', 64, 'De 8 a 64 bytes. A confirmação deve ser idêntica.');
field('confirmacao', 'Confirme a senha', '', $errors, 'password', 64);
?><button class="btn btn-primary" type="submit">Criar conta de funcionário</button></form><p class="mt-3"><a href="/auth/login.php">Já tenho uma conta</a></p><?php page_end();
