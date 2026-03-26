from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from urllib.parse import quote_plus
import pandas as pd 
# ==========================
# Configuração do banco
# ==========================
usuario = "ADM"                  # usuário do PostgreSQL
senha = "75106912"               # sua senha real
banco = "hokage_db"              # nome do banco
host = "localhost"               # localhost se estiver na sua máquina
porta = "5432"                   # porta padrão PostgreSQL

# Transforma a senha em formato seguro para URL
senha_url = quote_plus(senha)

# Monta a string de conexão
DATABASE_URL = f"postgresql://postgres:{senha_url}@{host}:{porta}/{banco}"

# ==========================
# SQLAlchemy
# ==========================
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ==========================
# Modelos
# ==========================
class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    idade = Column(Integer)

class Produto(Base):
    __tablename__ = "produtos"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    preco = Column(Float, nullable=False)

# Cria as tabelas no banco
Base.metadata.create_all(bind=engine)

# ==========================
# FastAPI
# ==========================
app = FastAPI()

# --------------------------
# Endpoints de teste
# --------------------------
@app.get("/")
def root():
    return {"mensagem": "FastAPI com PostgreSQL rodando!"}

@app.post("/produtos/csv/")
def importar_csv():
    df = pd.read_csv("games.csv")

    db = SessionLocal()

    for _, row in df.iterrows():
        produto = Produto(
            nome=row["nome"],
            preco=row["preco"]
        )
        db.add(produto)

    db.commit()
    db.close()

    return {"mensagem": "Importado com sucesso"}
# --------------------------
# Endpoints de usuários
# --------------------------
@app.post("/usuarios/")
def criar_usuario(nome: str, idade: int):
    db = SessionLocal()
    novo_usuario = Usuario(nome=nome, idade=idade)
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    db.close()
    return novo_usuario
df = pd.read_csv(r"C:/Users/Master Gameplay/Desktop/projeto_api/games.csv")
@app.get("/usuarios/")
def listar_usuarios():
    db = SessionLocal()
    usuarios = db.query(Usuario).all()
    db.close()
    return usuarios

# --------------------------
# Endpoints de produtos
# --------------------------
@app.post("/produtos/")
def criar_produto(nome: str, preco: float):
    db = SessionLocal()
    novo_produto = Produto(nome=nome, preco=preco)
    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)
    db.close()
    return novo_produto

@app.get("/produtos/")
def listar_produtos():
    db = SessionLocal()
    produtos = db.query(Produto).all()
    db.close()
    return produtos

@app.get("/produtos/buscar/")
def buscar_produto(nome: str):
    db = SessionLocal()
    resultado = db.query(Produto).filter(Produto.nome.ilike(f"%{nome}%")).all()
    db.close()
    return resultado