import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/loc-palavra')
def localizador_palavra(frase:str, palavraC:str):
  if frase.find(palavraC) != -1:
    return 'palavra encontrada!'
  else:
    return 'palavra não encontrada...'

if __name__ == "__main__":
  uvicorn.run(
    "localizador_palavra:app",
    port = 8006,
    reload = True
  )