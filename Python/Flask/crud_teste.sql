CREATE DATABASE crud_teste;

USE crud_teste;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    idade INT NOT NULL
);

INSERT INTO usuarios (nome, email, idade) VALUES
('Carlos Silva', 'carlos@email.com', 21),
('Mariana Oliveira', 'mariana@email.com', 25),
('João Santos', 'joao@email.com', 19),
('Ana Costa', 'ana@email.com', 32),
('Pedro Almeida', 'pedro@email.com', 28);