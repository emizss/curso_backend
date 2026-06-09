import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/censor')
def censor_palavrao(frase: str):
  posicao = frase.find('chato')
  nFrase = frase
  if posicao != -1:
    return (nFrase.replace('chato', '*****'))
    
  else:
    return frase

if __name__ == '__main__':
    uvicorn.run(
      'censor_palavrao:app',
      port = 8001,
      reload = True
    )