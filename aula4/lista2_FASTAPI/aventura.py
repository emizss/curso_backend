import uvicorn
from fastapi import FastAPI

app= FastAPI()

@app.get('/pontuacao')
def aventura(pts: int):
  if pts >= 0:
    if pts >= 0 and pts <= 100:
      return('Você é um iniciante!')
    elif pts >= 101 and pts <= 500:
      return('Você é um  aventureiro experiente!')
    elif pts >= 501 and pts <= 1000:
      return('Você é um mestre da aventura!')
    elif pts > 1000:
      return('Você é uma lenda viva!')
  else:
    return('Você precisa melhorar...')
  
if __name__ == "__main__":
  uvicorn.run(
    "aventura:app",
    port = 8000,
    reload = True
  )