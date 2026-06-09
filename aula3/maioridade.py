import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/maioridade/{idade}')
def maioridade(idade: int):
  if idade >= 18:
    return('Você é maior de idade')
  else:
    return('menor de idade')
if __name__ == "__main__":
    uvicorn.run(
        "maioridade:app",
        port = 8004,
        reload= True
    )