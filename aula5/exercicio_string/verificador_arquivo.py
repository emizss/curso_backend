import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/arquivo')
def verificador_arquivo(arquivo:str):
  validacoes = []
  if arquivo.endswith('.pdf'):
    validacoes.append('É .pdf')
  if arquivo.startswith('relatorio'):
    validacoes.append('Comeca com relatorio')

  if len(validacoes) > 0:
    return validacoes
  else:
    return 'OK'

if __name__ == "__main__":
  uvicorn.run(
    "verificador_arquivo:app",
    port = 8006,
    reload = True
  )