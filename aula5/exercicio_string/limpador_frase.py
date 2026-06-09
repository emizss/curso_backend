import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/limpador-frase')
def limpador_frase(frase: str):
  frase = frase.strip()
  return f'{frase}'



if __name__ == '__main__':
  uvicorn.run(
    'limpador_frase:app',
    port = 8001,
    reload = True
  )