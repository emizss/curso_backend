import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/vogais')
def analisador_vogais(palavra):
  qtd = palavra.count('a')
  return 'A vogal a aparece ',qtd

if __name__ == "__main__":
  uvicorn.run(
    "analisador_vogais:app",
    port = 8006
  )