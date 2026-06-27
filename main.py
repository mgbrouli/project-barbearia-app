from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, crud, schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema Barbearia v1")

@app.post("/cliente", response_model=schemas.ClienteResponse)
def create_cliente(cliente: schemas.ClienteCreate, db : Session = Depends(get_db)):
    return crud.criar_cliente(db=db, cliente=cliente)


@app.post("/servico", response_model=schemas.ServicoResponse)
def create_servico(servico: schemas.ServicoCreate, db: Session = Depends(get_db)):
    return crud.criar_servico(db=db, servico=servico)

@app.post("/agendar", response_model=list[schemas.AgendamentoResponse])
def agendar(agendamento: schemas.AgendamentoCreate, db: Session = Depends(get_db)):
    return crud.criar_agendamento(db=db, agendamento=agendamento)

@app.get("/agenda_dia/{data}")
def agenda_dia(data: str, db: Session = Depends(get_db)):
    return crud.get_agenda_dia(db=db, data=data)