import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/valida-senha')
def valida_senha(senha: str):
  tamanho = len(senha)

  validacoes = []
  if tamanho >= 6 and tamanho <= 10:
    validacoes.append("tamanho válido")
  if senha.find('#') > -1:
    validacoes.append("Senha possui #")
  if len(validacoes) == 2:
    return validacoes
  else:
    return "senha inválida"

if __name__ == "__main__":
  uvicorn.run(
    "valida_senha:app",
    port = 80,
    reload = True
  )