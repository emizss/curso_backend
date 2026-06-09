import uvicorn
from fastapi import FastAPI

app= FastAPI()
joia = False
@app.get('/vingador')
def vingador(pts: int, joia: bool):
  if pts > 50 and joia == True:
    return('Você é um vingador supremo!')
  else:
    return('Seu poder é insuficiente.')
if __name__ == "__main__":
  uvicorn.run(
    "vingador:app",
    port = 8000,
    reload = True
  )