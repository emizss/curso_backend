import uvicorn
from fastapi import FastAPI
app = FastAPI()

#variaveis globais
dados = {} #fora da funcao para acessar em outras funcoes dps

@app.get('/usuario')
def cadastrar_usuario(nome, senha,email):
  #validacoes
  global dados
  usuario = {}
  usuario ['nome'] = nome
  usuario['senha'] = senha
  usuario['email'] = email

  dados[email] = usuario
  return usuario
@app.get('/usuarios')
def todos_usuarios():
  return dados


if __name__ == "__main__":
  uvicorn.run(
    "usuario:app",
    port = 8006
  )