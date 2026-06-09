import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def verie():
  return 1
@app.get('/verificador-nome')
def verificador_nome(nome: str):
  nomeMaior = nome.upper()
  nomeMenor = nome.lower()
  nomeC = nome.capitalize()
  
  return f'nome em letras maiúsculas: {nomeMaior} / nome em letras minúsculas: {nomeMenor} / NOME: {nomeC}'

if __name__ == "__main__":
  uvicorn.run(
    "verificador_nome:app",
    port = 8001,
    reload = True
  )