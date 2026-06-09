from fastapi import APIRouter
from sqlalchemy import create_engine, text
#text passa sql como texto
router = APIRouter(prefix="/marca", tags=["Marcas"])
DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"

@router.get("/l3")
def marca():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select  m.nome_marca, p.nome_produto from marca m left join produtos p  on  m.id = p.marca_id;"""
      
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome da marca": linha[0],
          "Nome do produto": linha[1]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()
  
  
@router.get("/l4")
def marca():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select  m.nome_marca, p.nome_produto from marca m right join produtos p  on  m.id = p.marca_id;"""
                
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome da marca": linha[0],
          "Nome do produto": linha[1]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()