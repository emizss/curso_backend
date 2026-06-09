import uvicorn
from fastapi import FastAPI
app = FastAPI()

#variaveis globais
dados = {} #fora da funcao para acessar em outras funcoes dps

@app.get('/sistema-login')
def sistema_login(nome, senha, senhaC, email):
  global dados
  login = {}
  login['nome'] = nome
  login['senha'] = senha
  login['senhaC'] = senhaC
  login['email'] = email
  problemas = []
  nomeTam = len(nome)
  senhaTam = len(senha)
  emailT = email.split('@')
  
  if nome.strip() == '':
    problemas.append('O nome não pode ser vazio')
  if not (5 <= nomeTam <= 15):
    problemas.append('O nome precisa ter entre 5 e 15 caracteres')
  if senhaTam < 8:
    problemas.append('A senha precisa ter pelo menos 8 caracteres')
  if senha != senhaC:
    problemas.append('A senha precisa ser igual a da confirmação.')
  if email.find('@') == -1:
    problemas.append('O email precisa ter @')
  if len(emailT[0]) < 1:
    problemas.append('Precisa ter algo antes do @')
  if len(emailT[1]) < 1:
    problemas.append('Precisa ter algo depois do @')
  if len(problemas) > 0:
    return problemas
  else:
    return "Concluído!"
  
# @app.get('/')
# def todos_produtos():
  


if __name__ == "__main__":
  uvicorn.run(
    "sistema_login:app",
    port = 8006
  )