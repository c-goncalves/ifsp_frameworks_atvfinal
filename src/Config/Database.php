<?php

declare(strict_types=1);

namespace HelpDesk\Config;

use PDO;
use RuntimeException;

final class Database
{
    public static function connect(): PDO
    {
        $values = [];
        foreach (['DB_HOST', 'DB_PORT', 'DB_DATABASE', 'DB_USERNAME', 'DB_PASSWORD'] as $name) {
            $value = getenv($name);
            if ($value === false || $value === '') {
                throw new RuntimeException('Configuração de banco incompleta.');
            }
            $values[$name] = $value;
        }
        if (!preg_match('/^[a-zA-Z0-9_.-]+$/D', $values['DB_HOST'])
            || !ctype_digit($values['DB_PORT'])
            || !preg_match('/^[a-zA-Z0-9_]+$/D', $values['DB_DATABASE'])) {
            throw new RuntimeException('Configuração de banco inválida.');
        }
        $pdo = new PDO(
            sprintf('mysql:host=%s;port=%s;dbname=%s;charset=utf8mb4',
                $values['DB_HOST'], $values['DB_PORT'], $values['DB_DATABASE']),
            $values['DB_USERNAME'],
            $values['DB_PASSWORD'],
            [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
             PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
             PDO::ATTR_EMULATE_PREPARES => false,
             PDO::ATTR_TIMEOUT => 3,
             PDO::MYSQL_ATTR_FOUND_ROWS => true]
        );
        $pdo->exec("SET time_zone = '+00:00'");
        return $pdo;
    }
}
