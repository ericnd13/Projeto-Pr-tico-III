from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import models
from app import schemas


router = APIRouter(
    prefix="/disciplinas",
    tags=["Disciplinas"]
)


@router.get("/", response_model=list[schemas.DisciplinaResponse])
def listar_disciplinas(db: Session = Depends(get_db)):
    return db.query(models.Disciplina).all()