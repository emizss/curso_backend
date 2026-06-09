from fastapi import APIRouter
from sqlalchemy import create_engine, text
from pydantic import BaseModel
router = APIRouter(prefix="/produto", tags=["Produtos"])
#pip install psycopg2
DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"

class Produto(BaseModel):
  nome: str
  preco: float
  estoque: int
  id_marca: int
  
@router.post("/cadastrar")
def marca(produto: Produto):
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """INSERT INTO public.produtos
              (nome_produto, preco_produto, estoque, marca_id)
              VALUES(:nome, :preco, :estoque, :id_marca)"""
      dados = {
        "nome": produto.nome,
        "preco": produto.preco,
        "estoque": produto.estoque,
        "id_marca": produto.id_marca
      }
      
      conexao.execute(text(sql), dados)
  except Exception as erro:
    return erro
  engine.dispose()
      
