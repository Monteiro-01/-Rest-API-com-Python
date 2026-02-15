# classes do banco de dados 
from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils import ChoiceType 

# cria a conexão com o banco de dados, nesse caso um banco sqlite, e o nome do arquivo é banco.db
db = create_engine("sqlite:///banco.db")

# cria a base do banco de dados, onde as classes do banco de dados serão criadas a partir dessa base
Base = declarative_base() 

# cria as classes/tabelas do banco de dados
class Usuario(Base):
    __tablename__ = "usuarios" # nome da tabela no banco de dados

    id = Column("id",Integer, primary_key=True, autoincrement=True) # id do usuário, chave primária, autoincrementável
    name = Column("name",String) # nome do usuário
    email = Column("email",String, nullable=True) # email do usuário
    senha = Column("senha",String) # senha do usuário
    ativo = Column("ativo",Boolean) # se o usuário está ativo ou não
    admin = Column("admin",Boolean, default=False)
    
    def __init__(self, name, email, senha, ativo=True, admin=False): # se o usuário é admin ou não
        self.name = name
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin

# pedidos
class Pedido(Base):
    __tablename__ = "pedidos" # nome da tabela no banco de dados

    # STATUS_PEDIDOS = (
    #    ( "PENDENTE","PENDETE" ),
    #    ( "CANCELADO","CANCELADO" ),
    #   ( "FIANLIZADO","FINALIZADO" )
    #)

    id = Column("id",Integer, primary_key=True, autoincrement=True) # id do pedido, chave primária, autoincrementável
    status = Column("status",String) # status do pedido, padrão é "pendente","cancelado","finalizado"
    usuario = Column("usuario",Integer, ForeignKey("usuarios.id")) # id do usuário que fez o pedido, chave estrangeira
    preco = Column("preco",Float) # valor total do pedido

    def __init__(self, usuario="PENDETE", preco=0):
        self.usuario = usuario
        self.preco = preco
        self.status = "PENDENTE"
        
#Itens do pedido
class ItemPedido(Base):
    __tablename__ = "itens_pedido" # nome da tabela no banco de dados

    id = Column("id",Integer, primary_key=True, autoincrement=True) # id do item do pedido, chave primária, autoincrementável
    pedido = Column("pedido",Integer, ForeignKey("pedidos.id")) # id do pedido que o item pertence, chave estrangeira
    produto = Column("produto",String) # nome do produto
    quantidade = Column("quantidade",Integer) # quantidade do produto no pedido
    sabor = Column("sabor",String) # sabor do produto
    preco_unitario = Column("preco_unitario",Float) # preço unitário do produto

    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedido):
        self.quantidade = quantidade
        self.sabor = sabor
        self.preco_unitario = preco_unitario
        self.pedido = pedido

        
# excuta a criação dos metadados do seu banco (cria efetivamente as tabelas no banco de dados)