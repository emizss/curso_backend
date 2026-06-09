import uvicorn
from fastapi import FastAPI
app = FastAPI()

#variaveis globais
dados = {} #fora da funcao para acessar em outras funcoes dps

@app.get('/cadastro-c')
def cadastro_curriculo(nome:str, idade: int,nomeA: str, salP: float):
  curriculo = {}
  curriculo['nome'] = nome
  curriculo['idade'] = idade
  curriculo['nomeA'] = nomeA
  curriculo['salP'] = salP
  problemas = []
  if nome.strip() == '':
    problemas.append('Você precisa inserir um nome')
  if len(nome) < 3:
    problemas.append('O nome precisa ter no minimo 3 caracteres')
  if  idade  < 18 or idade > 65:
    print(type(idade), idade)
    problemas.append('A idade precisa estar entre 18 e 65 anos')
  if salP <= 0:
    problemas.append('A pretensão salarial precisa ser maior 0')
  if nomeA.endswith('.pdf') == False:
    problemas.append('O arquivo deve ser .pdf')
  if len(problemas) > 0:
    return problemas
  else:
    dados[nome] = curriculo
    return 'Curriculo cadastrado com sucesso'

@app.get('/curriculos')
def todos_c():
  return dados


if __name__ == "__main__":
  uvicorn.run(
    "cadastro_curriculo:app",
    port = 8000,
    reload=True
  )