from fastapi import Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import hashlib

from fastapi import FastAPI
from fastapi import Depends

from app.database import engine
from app.database import Base

from app import models

from app.routers import alunos
from app.routers import professores
from app.routers import disciplinas

from sqlalchemy.orm import Session


from app.database import get_db
from app import models

app = FastAPI(
    title="Sistema Escolar",
    version="1.0"
)

templates = Jinja2Templates(directory="app/templates")

Base.metadata.create_all(bind=engine)

app.include_router(alunos.router)
app.include_router(professores.router)
app.include_router(disciplinas.router)


@app.get("/")
def inicio():
    return {
        "mensagem": "API funcionando!"
    }

@app.get("/relatorio/disciplina/{id_disciplina}")
def relatorio_disciplina(id_disciplina: int, db: Session = Depends(get_db)):
    resultado = (
        db.query(
            models.Disciplina.nome.label("disciplina"),
            models.Aluno.nome.label("aluno"),
            models.Matricula.nota1,
            models.Matricula.nota2,
            models.Matricula.nota3,
            models.Matricula.nota4,
            models.Matricula.resultado_final,
        )
        .join(models.Matricula, models.Disciplina.id_disciplina == models.Matricula.id_disciplina)
        .join(models.Aluno, models.Aluno.id_aluno == models.Matricula.id_aluno)
        .filter(models.Disciplina.id_disciplina == id_disciplina)
        .all()
    )

    return [
        {
            "disciplina": r.disciplina,
            "aluno": r.aluno,
            "nota1": float(r.nota1),
            "nota2": float(r.nota2),
            "nota3": float(r.nota3),
            "nota4": float(r.nota4),
            "resultado_final": r.resultado_final,
        }
        for r in resultado
    ]

@app.get("/relatorio/aluno/{id_aluno}")
def relatorio_aluno(id_aluno: int, db: Session = Depends(get_db)):
    resultado = (
        db.query(
            models.Aluno.nome.label("aluno"),
            models.Disciplina.nome.label("disciplina"),
            models.Matricula.nota1,
            models.Matricula.nota2,
            models.Matricula.nota3,
            models.Matricula.nota4,
            models.Matricula.resultado_final,
        )
        .join(models.Matricula, models.Aluno.id_aluno == models.Matricula.id_aluno)
        .join(models.Disciplina, models.Disciplina.id_disciplina == models.Matricula.id_disciplina)
        .filter(models.Aluno.id_aluno == id_aluno)
        .all()
    )

    return [
        {
            "aluno": r.aluno,
            "disciplina": r.disciplina,
            "nota1": float(r.nota1),
            "nota2": float(r.nota2),
            "nota3": float(r.nota3),
            "nota4": float(r.nota4),
            "resultado_final": r.resultado_final,
        }
        for r in resultado
    ]

@app.get("/login", response_class=HTMLResponse)
def tela_login(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={}
    )


@app.post("/login")
def login(
    login: str = Form(...),
    senha: str = Form(...),
    db: Session = Depends(get_db)
):

    senha_md5 = hashlib.md5(
        senha.encode()
    ).hexdigest()

    usuario = (
        db.query(models.Usuario)
        .filter(
            models.Usuario.login == login,
            models.Usuario.senha_md5 == senha_md5
        )
        .first()
    )

    if usuario:
        return RedirectResponse(
            url="/menu",
            status_code=303
    )

    return HTMLResponse(
        "<h2>Usuário ou senha inválidos</h2>",
        status_code=401
    )

@app.get("/alunos_html", response_class=HTMLResponse)
def alunos_html(request: Request, db: Session = Depends(get_db)):

    alunos = db.query(models.Aluno).all()

    return templates.TemplateResponse(
        request=request,
        name="alunos.html",
        context={
            "alunos": alunos
        }
    )

@app.get("/professores_html", response_class=HTMLResponse)
def professores_html(request: Request, db: Session = Depends(get_db)):

    professores = db.query(models.Professor).all()

    return templates.TemplateResponse(
        request=request,
        name="professores.html",
        context={
            "professores": professores
        }
    )

@app.get("/logout")
def logout():

    return RedirectResponse(
        url="/login",
        status_code=303
    )

@app.get("/relatorio_disciplina_html/{id_disciplina}", response_class=HTMLResponse)
def relatorio_disciplina_html(
    id_disciplina: int,
    request: Request,
    db: Session = Depends(get_db)
):

    resultado = (
        db.query(
            models.Disciplina.nome.label("disciplina"),
            models.Aluno.nome.label("aluno"),
            models.Matricula.nota1,
            models.Matricula.nota2,
            models.Matricula.nota3,
            models.Matricula.nota4,
            models.Matricula.resultado_final,
        )
        .join(models.Matricula, models.Disciplina.id_disciplina == models.Matricula.id_disciplina)
        .join(models.Aluno, models.Aluno.id_aluno == models.Matricula.id_aluno)
        .filter(models.Disciplina.id_disciplina == id_disciplina)
        .all()
    )

    dados = [
        {
            "disciplina": r.disciplina,
            "aluno": r.aluno,
            "nota1": float(r.nota1),
            "nota2": float(r.nota2),
            "nota3": float(r.nota3),
            "nota4": float(r.nota4),
            "resultado_final": r.resultado_final,
        }
        for r in resultado
    ]

    return templates.TemplateResponse(
        request=request,
        name="relatorio_disciplina.html",
        context={"dados": dados},
    )

@app.get("/relatorio_aluno_html/{id_aluno}", response_class=HTMLResponse)
def relatorio_aluno_html(
    id_aluno: int,
    request: Request,
    db: Session = Depends(get_db)
):

    resultado = (
        db.query(
            models.Aluno.nome.label("aluno"),
            models.Disciplina.nome.label("disciplina"),
            models.Matricula.nota1,
            models.Matricula.nota2,
            models.Matricula.nota3,
            models.Matricula.nota4,
            models.Matricula.resultado_final,
        )
        .join(models.Matricula, models.Aluno.id_aluno == models.Matricula.id_aluno)
        .join(models.Disciplina, models.Disciplina.id_disciplina == models.Matricula.id_disciplina)
        .filter(models.Aluno.id_aluno == id_aluno)
        .all()
    )

    dados = [
        {
            "aluno": r.aluno,
            "disciplina": r.disciplina,
            "nota1": float(r.nota1),
            "nota2": float(r.nota2),
            "nota3": float(r.nota3),
            "nota4": float(r.nota4),
            "resultado_final": r.resultado_final,
        }
        for r in resultado
    ]

    return templates.TemplateResponse(
        request=request,
        name="relatorio_aluno.html",
        context={"dados": dados},
    )


@app.get("/menu", response_class=HTMLResponse)
def menu(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="menu.html",
        context={}
    )