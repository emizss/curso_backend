import uvicorn
from fastapi import FastAPI
app = FastAPI()

#variaveis globais
dados = {} #fora da funcao para acessar em outras funcoes dps

@app.get('/maratona')
def maratona(nome, distancia: float, cpf, tempoEs: float):
  global dados
  login = {}
  login['nome'] = nome
  login['distancia'] = distancia
  login['cpf'] = cpf
  login['tempoEs'] = tempoEs
  problemas = []
  nomeC = nome.split(" ")
  if len(nomeC) < 2:
    problemas.append('Nome incompleto')
  if not(distancia == 5 or distancia == 10 or distancia == 21 or distancia ==42):
    problemas.append('Distancia invalida')
  if len(cpf) != 11:
    problemas.append('CPF invalido')
  if tempoEs >= 300:
    problemas.append('O tempo estimado deve ser menor que 300 minutos')
  if len(problemas) > 0:
    return problemas
  else:
    return "Concluido!"
  
  
# @app.get('/')
# def todos_produtos():
  


if __name__ == "__main__":
  uvicorn.run(
    "maratona:app",
    port = 8007
  )