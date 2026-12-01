<?php

declare(strict_types=1);
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
methods('POST');
if (!current_user()) { redirect('/auth/login.php'); }
check_csrf();
$_SESSION = [];
$options = session_get_cookie_params();
setcookie(session_name(), '', ['expires'=>time()-3600, 'path'=>$options['path'], 'secure'=>$options['secure'], 'httponly'=>true, 'samesite'=>'Lax']);
session_destroy();
redirect('/auth/login.php');
