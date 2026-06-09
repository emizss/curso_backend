import uvicorn
from fastapi import FastAPI

app= FastAPI()

senhaM = 'abracadabra'
@app.get('/checando-senha')
def check_senha(senha):
  if senha == senhaM:
    return('Acesso concedido!')
  else:
    return('Senha incorreta. Tente novamente.')
if __name__ == "__main__":
  uvicorn.run(
    "check_senha:app",
    port = 8000,
    reload = True
  )