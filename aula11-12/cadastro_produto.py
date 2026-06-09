import uvicorn
from fastapi import FastAPI

from sqlalchemy import create_engine, text

app = FastAPI()

@app.get('/cadastrar')
def cadastrar(nome: str, preco):
  #validacoes regra de negócio
  try:
    preco = preco.replace(',','.')
    preco = float(preco)
  except:
    return 'Valor do produto inválido'
  #insercao no banco de dados
  # DSN -> fomarto domain server name
  #DATABASE_URL = 'postgresql://usuario:senha@servidor:porta/banco'
  DATABASE_URL = 'postgresql://postgres:123@localhost:5432/lojinha' 
  
  engine = create_engine(DATABASE_URL)
  try:
    #engine.connect()
    with engine.begin() as con:
      sql = """INSERT INTO public.produto(
      nome, categoria) VALUES (?, ?);"""
    con.execute(text(sql))
  except Exception as e:
    return e
  engine.dispose() 
  
if __name__ == '__main__':
  uvicorn.run(
    "cadastro_produto:app",
    port = 80,
    reload = True
  )