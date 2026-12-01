<?php

declare(strict_types=1);
require dirname(__DIR__) . '/src/Security/bootstrap.php';
methods('GET');
db()->query('SELECT 1')->fetchColumn();
$user = current_user();
redirect($user ? home($user) : '/auth/login.php');
