from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import DECIMAL

from sqlalchemy.orm import relationship

from app.database import Base


class Aluno(Base):

    __tablename__ = "aluno"

    id_aluno = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100))
    rua = Column(String(100))
    numero = Column(Integer)
    bairro = Column(String(100))
    cidade = Column(String(100))
    estado = Column(String(2))
    telefone = Column(String(20))


class Professor(Base):

    __tablename__ = "professor"

    id_professor = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100))
    rua = Column(String(100))
    numero = Column(Integer)
    bairro = Column(String(100))
    cidade = Column(String(100))
    estado = Column(String(2))
    telefone = Column(String(20))


class Disciplina(Base):

    __tablename__ = "disciplina"

    id_disciplina = Column(Integer, primary_key=True, index=True)

    nome = Column(String(100))

    horario = Column(String(30))

    id_professor = Column(
        Integer,
        ForeignKey("professor.id_professor")
    )


class Matricula(Base):

    __tablename__ = "matricula"

    id_matricula = Column(Integer, primary_key=True, index=True)

    id_aluno = Column(
        Integer,
        ForeignKey("aluno.id_aluno")
    )

    id_disciplina = Column(
        Integer,
        ForeignKey("disciplina.id_disciplina")
    )

    nota1 = Column(DECIMAL(4,2))
    nota2 = Column(DECIMAL(4,2))
    nota3 = Column(DECIMAL(4,2))
    nota4 = Column(DECIMAL(4,2))

    resultado_final = Column(String(20))


class Usuario(Base):

    __tablename__ = "usuario"

    id_usuario = Column(Integer, primary_key=True, index=True)

    login = Column(String(50))

    senha_md5 = Column(String(32))