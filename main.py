from fastapi import FastAPI

app = FastAPI()

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router, prefix="/auth")
app.include_router(order_router, prefix="/pedidos")

 # 

# uvicorn main:app --reload: Comando para rodar o servidor de desenvolvimento do FastAPI, onde "main" é o nome do arquivo (sem a extensão .py) e "app" é o nome da instância do FastAPI criada no arquivo main.py. O parâmetro --reload faz com que o servidor reinicie automaticamente sempre que houver uma mudança no código, facilitando o desenvolvimento.
# alembic revision --autogenerate -m "Initial Migration": Toda vez que fizer alterações no models.py, é necessário criar uma nova migração para atualizar o banco de dados com as novas alterações.
# alembic upgrade head: Aplica a migração mais recente ao banco de dados, ou seja, atualiza o banco de dados para a versão mais recente definida nas migrações.