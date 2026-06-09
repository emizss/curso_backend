from fastapi import APIRouter
from sqlalchemy import create_engine, text
from pydantic import BaseModel
router = APIRouter(prefix="/itens-compra", tags=["Itens-compras"])

DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"

class Compra(BaseModel):
  id_pedido: int
  id_produto: int
  quantidade: int
  preco_unitario: float
  
@router.post("/cadastrar")
def compra(compra: Compra):
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """INSERT INTO public.itens_compra
                      (pedido_id, produto_id, quantidade, preco_unitario)
                    VALUES(:id_pedido, :id_produto, :quantidade, :preco_unitario)"""
      dados = {
        "id_pedido": compra.id_pedido,
        "id_produto": compra.id_produto,
        "quantidade": compra.quantidade,
        "preco_unitario": compra.preco_unitario
      }
      
      conexao.execute(text(sql), dados)
  except Exception as erro:
    return erro
  engine.dispose()
      
