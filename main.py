from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal

# Cria as tabelas no banco de dados
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Função para abrir e fechar a conexão com o banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def ler_raiz():
    return {"mensagem": "A API da FCC está rodando com CRUD completo!"}

# ==========================================
# C - CREATE (Criar Aluno)
# ==========================================
@app.post("/alunos/", response_model=schemas.Aluno)
def criar_aluno(aluno: schemas.AlunoCreate, db: Session = Depends(get_db)):
    db_aluno = models.Aluno(
        nome_completo=aluno.nome_completo,
        data_nascimento=aluno.data_nascimento,
        sexo=aluno.sexo,
        bairro=aluno.bairro,
        contato_urgencia=aluno.contato_urgencia,
        necessidade_especial=aluno.necessidade_especial
    )
    db.add(db_aluno)
    db.commit()
    db.refresh(db_aluno)
    return db_aluno

# ==========================================
# R - READ (Ler/Listar Alunos)
# ==========================================
# 1. Listar todos os alunos
@app.get("/alunos/", response_model=list[schemas.Aluno])
def listar_alunos(db: Session = Depends(get_db)):
    alunos = db.query(models.Aluno).all()
    return alunos

# 2. Buscar apenas um aluno pelo ID
@app.get("/alunos/{aluno_id}", response_model=schemas.Aluno)
def buscar_aluno(aluno_id: int, db: Session = Depends(get_db)):
    aluno = db.query(models.Aluno).filter(models.Aluno.id == aluno_id).first()
    if aluno is None:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    return aluno

# ==========================================
# U - UPDATE (Atualizar Aluno)
# ==========================================
@app.put("/alunos/{aluno_id}", response_model=schemas.Aluno)
def atualizar_aluno(aluno_id: int, aluno_atualizado: schemas.AlunoCreate, db: Session = Depends(get_db)):
    aluno = db.query(models.Aluno).filter(models.Aluno.id == aluno_id).first()
    if aluno is None:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    
    # Atualiza os campos
    aluno.nome_completo = aluno_atualizado.nome_completo
    aluno.data_nascimento = aluno_atualizado.data_nascimento
    aluno.sexo = aluno_atualizado.sexo
    aluno.bairro = aluno_atualizado.bairro
    aluno.contato_urgencia = aluno_atualizado.contato_urgencia
    aluno.necessidade_especial = aluno_atualizado.necessidade_especial

    db.commit()
    db.refresh(aluno)
    return aluno

# ==========================================
# D - DELETE (Deletar Aluno)
# ==========================================
@app.delete("/alunos/{aluno_id}")
def deletar_aluno(aluno_id: int, db: Session = Depends(get_db)):
    aluno = db.query(models.Aluno).filter(models.Aluno.id == aluno_id).first()
    if aluno is None:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    
    db.delete(aluno)
    db.commit()
    return {"mensagem": f"Aluno {aluno_id} removido com sucesso!"}