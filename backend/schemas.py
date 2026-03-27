from pydantic import BaseModel

class AlunoBase(BaseModel):
    nome_completo: str
    data_nascimento: str
    sexo: str
    bairro: str
    contato_urgencia: str
    necessidade_especial: str

class AlunoCreate(AlunoBase):
    pass

class Aluno(AlunoBase):
    id: int

    class Config:
        from_attributes = True