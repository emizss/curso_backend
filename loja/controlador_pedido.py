from fastapi import APIRouter
from sqlalchemy import create_engine, text
from pydantic import BaseModel
router = APIRouter(prefix="/pedido", tags=["Pedidos"])

DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"

class Pedido(BaseModel):
  id_cliente: int
  data: str
  status: str
  
@router.post("/cadastrar")
def marca(pedido: Pedido):
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """INSERT INTO public.pedidos
                  (cliente_id, data_pedido, status)
            VALUES(:id_cliente, :data, :status)"""
      dados = {
        "id_cliente": pedido.id_cliente,
        "data": pedido.data,
        "status": pedido.status
      }
      
      conexao.execute(text(sql), dados)
  except Exception as erro:
    return erro
  engine.dispose()
      
