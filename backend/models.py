from sqlalchemy import Column, Integer, String
from database import Base

class Aluno(Base):
    __tablename__ = "alunos"

    id = Column(Integer, primary_key=True, index=True)
    nome_completo = Column(String, index=True)
    data_nascimento = Column(String)
    sexo = Column(String)
    bairro = Column(String)
    contato_urgencia = Column(String)
    necessidade_especial = Column(String)