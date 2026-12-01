<?php

declare(strict_types=1);

if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require dirname(__DIR__) . '/vendor/autoload.php';

// JSON por stdin: não expõe senhas em argumentos, logs ou código-fonte.
try {
    $credentials = json_decode(stream_get_contents(STDIN), true, 512, JSON_THROW_ON_ERROR);
    $db = HelpDesk\Config\Database::connect();
    $db->beginTransaction();
    $people = [['Carlos', 'carlos@example.test', 'funcionario'], ['Mariana', 'mariana@example.test', 'funcionario'], ['Roberto', 'roberto@example.test', 'administrador']];
    foreach ($people as [$name, $email, $role]) {
        $query = $db->prepare('SELECT id, perfil, password_hash FROM users WHERE email = ?');
        $query->execute([$email]);
        $user = $query->fetch();
        $password = $credentials[$email] ?? null;
        if (!is_string($password) || strlen($password) < 8 || strlen($password) > 64) {
            throw new RuntimeException('Credenciais demonstrativas inválidas.');
        }
        if ($user) {
            if ($user['perfil'] !== $role || !password_verify($password, $user['password_hash'])) {
                throw new RuntimeException('Base demonstrativa divergente; dados preservados.');
            }
            // Não recriar chamados removidos ou modificar a base já utilizada.
            continue;
        }
        $query = $db->prepare('INSERT INTO users (nome,email,password_hash,perfil) VALUES (?,?,?,?)');
        $query->execute([$name, $email, password_hash($password, PASSWORD_DEFAULT), $role]);
        $id = $db->lastInsertId();
        if ($role === 'funcionario') {
            $insert = $db->prepare('INSERT INTO tickets (user_id,titulo,descricao,categoria,prioridade,status,resposta) VALUES (?,?,?,?,?,?,?)');
            foreach (['pendente','em_atendimento','resolvido'] as $status) {
                $insert->execute([$id, "Suporte de demonstração — $name — $status", 'Solicitação fictícia para verificar o fluxo de atendimento.', 'software', 'media', $status, $status === 'resolvido' ? 'Atendimento demonstrativo concluído.' : null]);
            }
        }
    }
    $db->commit();
    echo "Seed verificado sem duplicação ou alteração de usuários existentes.\n";
} catch (Throwable $e) {
    if (isset($db) && $db->inTransaction()) { $db->rollBack(); }
    fwrite(STDERR, "Seed não aplicado; verifique schema e credenciais demonstrativas locais. Dados preservados.\n");
    exit(1);
}
