import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/valida-email')
def valida_email(email: str):
  validacoes = []
  email = email.strip()
  partes = email.split('@')
  
  if len(partes) < 2:
    #validacoes.append("Não possui @")
    return "Email sem @, não tem como prosseguir com as validacoes"
  if len(partes) > 2:
    validacoes.append("Possui mais de um @")
  if len(partes[0]) < 1:
    validacoes.append('Começa com @')
  dominio = partes[1].split('.')
  if len(dominio) > 1:
    if len(dominio[0]) <1:
      validacoes.append('Precsa ter algo escrito antes do ponto')
      if partes[1].endswith('.') == True:
        validacoes.append('email invalido, nao pode terminar com ponto') 
  else:
    validacoes.append('Não tem ponto, precisa ter no mínimo 1')
  if len(validacoes) == 0:
    return 'Email válido'
  else:
    return validacoes
if __name__ == "__main__":
  uvicorn.run(
    "valida_email2:app",
    port = 9000,
    reload = True
  )