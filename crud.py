from sqlalchemy.orm import Session
import models, schemas


def criar_cliente(db: Session, cliente: schemas.ClienteCreate):
    db_cliente = models.Cliente(**cliente.model_dump())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

def criar_servico(db: Session, servico: schemas.ServicoCreate):
    db_servico = models.Servico(**servico.model_dump())
    db.add(db_servico)
    db.commit()
    db.refresh(db_servico)
    return db_servico

def criar_agendamento(db: Session, agendamento: schemas.AgendamentoCreate):
    db_ag = models.Agendamento(**agendamento.model_dump())
    db.add(db_ag)
    db.commit()
    db.refresh(db_ag)
    return db_ag

def get_agenda_dia(db: Session, data: str):
    return db.query(models.Agendamento).filter(models.Agendamento.data_hora.like(f"{data}%")).all()

