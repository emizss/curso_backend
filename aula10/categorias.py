import uvicorn
from fastapi import FastAPI

app = FastAPI()

loja = {}

@app.get('/cadastrar-categoria')
def cadastrar_categoria(nome):
  global loja
  loja[nome] = []
  return loja
  
@app.get('/adicionar-produto')
def adiconar_produto(categoria, nome, preco: float):
  produto = {
    'nome': nome,
    'preco': preco
  }
  if categoria not in loja:
    return 'Categoria nao existe'
  lista = loja[categoria]
  lista.append(produto)
  
@app.get('/')
def ver_loja():
  return loja
  
  if '__name__' == '__main__':
    uvicorn.run(
      'categorias:app',
      port = 80
    )