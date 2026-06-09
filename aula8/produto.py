import uvicorn
from fastapi import FastAPI
app = FastAPI()

@app.get('/produto')
def cadastrar_produto(
    nome,
    preco,
    qtd: int,
    categoria
):
  problemas = []
  if nome.strip() == '':
    problemas.append('Nome não pode ser vazio')
  try:
    preco = preco.replace(',','.')
    preco = float(preco)
    if preco < 0:
      problemas.append('O preco precisa ser maior que 0')
  except:
    problemas.append('O preco possui valor invalido')
    
  if qtd <= 0:
    problemas.append('A quantidade não pode ser negativa')
  categoria = categoria.lower()
  if not (categoria == 'eletronicos' or categoria == 'alimentos' or categoria == 'vestuario'):
    problemas.append('Categoria invalida')
  if len(problemas) > 0:
    return problemas
  
  else:
    return 'Dados validos, na próxima aula vamos salavar no banco de dados'
  
if __name__ == "__main__":
  uvicorn.run(
    "produto:app",
    port = 8006
  )