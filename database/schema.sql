-- Fase 02: aplicacao explicita em volume existente; nunca remove dados.
CREATE TABLE IF NOT EXISTS users (
 id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
 nome VARCHAR(100) NOT NULL,
 email VARCHAR(254) NOT NULL,
 password_hash VARCHAR(255) NOT NULL,
 perfil ENUM('funcionario','administrador') NOT NULL DEFAULT 'funcionario',
 created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
 UNIQUE KEY uq_users_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS tickets (
 id INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
 user_id INT UNSIGNED NOT NULL,
 titulo VARCHAR(150) NOT NULL,
 descricao TEXT NOT NULL,
 categoria ENUM('hardware','software','rede','outros') NOT NULL,
 prioridade ENUM('baixa','media','alta') NOT NULL,
 status ENUM('pendente','em_atendimento','resolvido') NOT NULL DEFAULT 'pendente',
 resposta TEXT NULL DEFAULT NULL,
 created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
 updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
 KEY idx_tickets_user_status (user_id,status),
 KEY idx_tickets_status (status),
 CONSTRAINT fk_tickets_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
