CREATE DATABASE escola;

USE escola;


CREATE TABLE aluno(
id_aluno INT AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(100),
rua VARCHAR(100),
numero INT,
bairro VARCHAR(100),
cidade VARCHAR(100),
estado VARCHAR(50),
telefone VARCHAR(20)
);



CREATE TABLE professor(
id_professor INT AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(100),
rua VARCHAR(100),
numero INT,
bairro VARCHAR(100),
cidade VARCHAR(100),
estado VARCHAR(50),
telefone VARCHAR(20)
);



CREATE TABLE disciplina(
id_disciplina INT AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(100),
horario VARCHAR(50),

id_professor INT,

FOREIGN KEY(id_professor)
REFERENCES professor(id_professor)
);



CREATE TABLE matricula(

id_matricula INT AUTO_INCREMENT PRIMARY KEY,

id_aluno INT,

id_disciplina INT,


nota1 FLOAT,
nota2 FLOAT,
nota3 FLOAT,
nota4 FLOAT,


resultado_final VARCHAR(30),


FOREIGN KEY(id_aluno)
REFERENCES aluno(id_aluno),


FOREIGN KEY(id_disciplina)
REFERENCES disciplina(id_disciplina)

);



CREATE TABLE usuario(

id_usuario INT AUTO_INCREMENT PRIMARY KEY,

login VARCHAR(50),

senha_md5 VARCHAR(100)

);

INSERT INTO aluno
(nome, rua, numero,bairro,cidade,estado,telefone)

VALUES

('João Silva',
'Rua A',
100,
'Centro',
'Campinas',
'SP',
'19999999999'),


('Maria Souza',
'Rua B',
200,
'Taquaral',
'Campinas',
'SP',
'19888888888');

INSERT INTO professor
(nome,rua,numero,bairro,cidade,estado,telefone)

VALUES

('Carlos Oliveira',
'Rua X',
50,
'Centro',
'Campinas',
'SP',
'19777777777');

INSERT INTO disciplina

(nome,horario,id_professor)

VALUES

('Banco de Dados',
'19:00',
1);

INSERT INTO matricula

(id_aluno,id_disciplina,
nota1,nota2,nota3,nota4,
resultado_final)

VALUES

(1,1,8,7,9,10,
'Aprovado');

SELECT * FROM usuario;

INSERT INTO usuario
(login, senha_md5)

VALUES

('admin',
'e10adc3949ba59abbe56e057f20f883e');

SELECT

a.nome AS aluno,

d.nome AS disciplina,

m.nota1,
m.nota2,
m.nota3,
m.nota4,

m.resultado_final

FROM matricula m

INNER JOIN aluno a
ON a.id_aluno = m.id_aluno

INNER JOIN disciplina d
ON d.id_disciplina = m.id_disciplina;

-- relatorio diário
SELECT

d.nome AS disciplina,

a.nome AS aluno,

m.nota1,

m.nota2,

m.nota3,

m.nota4,

m.resultado_final

FROM matricula m

INNER JOIN aluno a
ON a.id_aluno = m.id_aluno

INNER JOIN disciplina d
ON d.id_disciplina = m.id_disciplina

ORDER BY d.nome, a.nome;