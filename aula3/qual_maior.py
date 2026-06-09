
import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/maior/{n1}/{n2}')
#temp = float(input('Insira a temperatura: '))
def qual_maior(n1:int, n2:int):
  if n1 != n2:
    if n1 > n2:
      return(f'{n1} é MAIOR, {n2} é MENOR')
    else:
      return(f'{n2} é MAIOR, {n1} é MENOR')
  else:
    return("Os valores são iguais")
    
    
if __name__ == "__main__":
    uvicorn.run(
        "qual_maior:app",
        port = 8003,
        reload= True
    )