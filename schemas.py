from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ClienteCreate(BaseModel):
    nome: str
    whatsapp: str
    
class ServicoCreate(BaseModel):
    nome: str
    preco: float

class AgendamentoCreate(BaseModel):
    cliente_id: int
    servico_id: int
    data_hora: datetime
    



class ClienteResponse(ClienteCreate):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

class ServicoResponse(ServicoCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
    
class AgendamentoResponse(AgendamentoCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
