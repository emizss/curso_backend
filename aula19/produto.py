from fastapi import APIRouter
from sqlalchemy import create_engine, text
#text passa sql como texto
router = APIRouter(prefix="/produto", tags=["Produtos"])
DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"

@router.get("/l1")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, m.nome_marca from produtos p
                    left join marca m on p.marca_id = m.id;"""
                
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome do produto": linha[0],
          "Nome da marca": linha[1]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()
  
  
@router.get("/l2")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, m.nome_marca from produtos p 
                      left join marca m on p.marca_id = m.id
                      where p.preco_produto < 200;"""
                
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome do produto": linha[0],
          "Nome da marca": linha[1]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()