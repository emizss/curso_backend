from fastapi import APIRouter
from sqlalchemy import create_engine, text
from pydantic import BaseModel
router = APIRouter(prefix="/marca", tags=["Marcas"])

DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"

class Marca(BaseModel):
  nome: str
  pais: str
  cnpj: str
  
@router.post("/cadastrar")
def marca(marca: Marca):
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """INSERT INTO public.marca
                          (nome_marca, pais_origem, cnpj)
                      VALUES(:nome, :pais, :cnpj)"""
      dados = {
        "nome": marca.nome,
        "pais": marca.pais,
        "cnpj": marca.cnpj
      }
      
      conexao.execute(text(sql), dados)
  except Exception as erro:
    return erro
  engine.dispose()
      
