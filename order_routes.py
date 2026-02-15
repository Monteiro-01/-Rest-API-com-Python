from fastapi import APIRouter

order_router = APIRouter(prefix="/pedidos", tags=["pedidos"]) #tags para nomear um lista ou caminho  e prefixo de autenticação

@order_router.get("/")
async def pedidos():
    """
    Essa é a rota padrão de pedidos do nosso sistema. Todas as rotas dos pedidos precisam de autenticação.
    """
    return {"message": "você está na rota de pedidos"}

