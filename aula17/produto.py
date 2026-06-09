from fastapi import APIRouter
from sqlalchemy import create_engine, text
from pydantic import BaseModel
router = APIRouter(prefix="/produto", tags=["Produtos"])
#pip install psycopg2
DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"


@router.get("/j1")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, m.nome_marca from produtos p 
                inner join marca m on p.marca_id = m.id;"""
                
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
  
@router.get("/j2")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, p.preco_produto, m.pais_origem from produtos p
                inner join marca m on p.marca_id = m.id;"""
                
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome do produto": linha[0],
          "Nome da marca": linha[1],
          "País de origem": linha[2]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()
  

@router.get("/j3")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, m.nome_marca from produtos p
                inner join marca m on p.marca_id = m.id
                  where p.preco_produto > 500.0;"""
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
  
@router.get("/j4")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """SELECT m.nome_marca, p.nome_produto, p.preco_produto FROM produtos p
              INNER JOIN marca m ON p.marca_id = m.id
              ORDER BY m.nome_marca ASC, p.preco_produto desc;"""
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome do produto": linha[0],
          "Nome da marca": linha[1],
          "Preço do produto": linha[2]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()


@router.get("/j5")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, p.preco_produto from produtos p 
                inner join marca m on p.marca_id = m.id
                where m.pais_origem = 'Brasil';"""
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome do produto": linha[0],
          "Preço do produto": linha[1]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()
  
@router.get("/j6")
def produto():
  engine = create_engine(DATABASE_URL)
  
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, m.nome_marca, p.estoque from produtos p 
                inner join marca m on p.marca_id = m.id
                where m.nome_marca = 'TechWave' or m.nome_marca = 'StyleWear';"""
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome do produto": linha[0],
          "Nome da marca": linha[1],
          "Estoque": linha[2]
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()
  
@router.get("/j7")
def produto():
  engine = create_engine(DATABASE_URL)
  try:
    with engine.begin() as conexao:
      sql = """select p.nome_produto, m.nome_marca from produtos p 
                inner join marca m on p.marca_id = m.id
                order by p.preco_produto desc limit 1;"""
      linhas = conexao.execute(text(sql))
      resultado = []
      #para cada linha dentro de linhas
      for linha in linhas.fetchall():
        resultado_linha = {
          "Nome do produto": linha[0],
          "Nome da marca": linha[1],
        }
        resultado.append(resultado_linha)
      return resultado
  except Exception as erro:
    return erro
  engine.dispose()
  
