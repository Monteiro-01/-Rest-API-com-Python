from fastapi import APIRouter
from models import Usuario, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"]) #tags para nomear um lista ou caminho  e prefixo de autenticação

@auth_router.get("/")
async def home():
    """
    Essa é a rota padrão de autenticação do nosso sistema.
    """
    return {"message": "Você acessou a rota de autenticação!", "autenticado": False}

@auth_router.post("/criar_conta")
async def criar_conta(email: str, senha: str, name: str):
    Session = sessionmaker(bind=db) #cria uma sessão para interagir com o banco de dados
    session = Session()
    usuario = session.query(Usuario).filter(Usuario.email == email).first() #verifica se o email já existe no banco de dados
    if usuario:
        return {"message": "Email já está cadastrado!"}
    else:
        novo_usuario = Usuario(email=email, senha=senha, name=name) #cria um novo usuário
        session.add(novo_usuario) #adiciona o novo usuário à sessão
        session.commit() #salva as alterações no banco de dados
        return {"message": "Conta criada com sucesso!"}
