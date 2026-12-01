<?php
require dirname(__DIR__, 2) . '/src/Security/bootstrap.php';
require dirname(__DIR__, 2) . '/src/Repositories/tickets.php';
methods('GET'); $user = require_user('administrador'); dashboard($user);
