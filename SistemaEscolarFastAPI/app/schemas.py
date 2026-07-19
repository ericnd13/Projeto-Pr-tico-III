from pydantic import BaseModel


class AlunoResponse(BaseModel):
    id_aluno: int
    nome: str
    rua: str | None = None
    numero: int | None = None
    bairro: str | None = None
    cidade: str | None = None
    estado: str | None = None
    telefone: str | None = None

    model_config = {
        "from_attributes": True
    }

class ProfessorResponse(BaseModel):
    id_professor: int
    nome: str
    rua: str | None = None
    numero: int | None = None
    bairro: str | None = None
    cidade: str | None = None
    estado: str | None = None
    telefone: str | None = None

    model_config = {
        "from_attributes": True
    }

class DisciplinaResponse(BaseModel):

    id_disciplina:int

    nome:str

    horario:str

    id_professor:int

    model_config={
        "from_attributes":True
    }

