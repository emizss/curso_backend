import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/triangulo/{l1}/{l2}/{l3}')
def triangulo(l1:int,l2:int,l3:int):
  resp = l1+l2
  if resp > l3:
    return("É um triângulo!")
  else:
    return("Não é um triângulo.")
if __name__ == "__main__":
    uvicorn.run(
        "triangulo:app",
        port = 8004,
        reload= True
    )