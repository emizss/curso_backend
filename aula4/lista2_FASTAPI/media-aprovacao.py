import uvicorn
from fastapi import FastAPI

app= FastAPI()

@app.get('/media-aprovacao')
def media_aprovacao(n1: float, n2: float, n3: float):
  mediaF = (n1+n2+n3)/3.0
  if mediaF >= 7.0:
    return('Parabéns, você foi aprovado!')
  if mediaF >= 5.0 and mediaF <= 6.9:
    return('Você está de recuperação.')
  if mediaF < 5.0:
    return('Infelizmente você foi reprovado.')
  
if __name__ == "__main__":
  uvicorn.run(
    "media-aprovacao:app",
    port = 8000,
    reload = True
  )