import uvicorn
from fastapi import FastAPI

app= FastAPI()
numS = 18
@app.get('/adivinha')
def adivinha(num: int):
  if num == numS:
    return('Parabéns! Você adivinhou o número!')
  else:
    return('Você errou. Tente de novo.')
if __name__ == "__main__":
  uvicorn.run(
    "adivinha:app",
    port = 8000,
    reload = True
  )