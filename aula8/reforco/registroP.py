import uvicorn
from fastapi import FastAPI
app = FastAPI()

#variaveis globais
dados = {} #fora da funcao para acessar em outras funcoes dps

@app.get('/registroP')
def registro_produto(nome:str, qtdE: int, categoria: str, preco):
  produto = {}
  produto['nome'] = nome
  produto['qtdE'] = qtdE
  produto['categoria'] = categoria
  produto['preco'] = preco
  problemas = []
  if nome.strip() == '':
    problemas.append('Nome não pode ser vazio')
  try:
    preco = preco.replace(',','.')
    preco = float(preco)
    if preco <= 0:
      problemas.append('O preco precisa ser maior que 0')
  except:
    problemas.append('O preco possui valor invalido')
    
  if qtdE <= 0:
    problemas.append('A quantidade não pode ser menor ou igual a 0')
  categoria = categoria.lower()
  if not (categoria == 'eletronicos' or categoria == 'alimentos' or categoria == 'vestuario'):
    problemas.append('Categoria invalida')
  if len(problemas) > 0:
    return problemas
  else:
    dados[nome] = produto
    return('Dados validos!')
    

@app.get('/produtos')
def todos_produtos():
  return dados


if __name__ == "__main__":
  uvicorn.run(
    "registroP:app",
    port = 80
  )