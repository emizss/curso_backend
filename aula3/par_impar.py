import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/par-impar/{num}')
def par_impar(num:int):
  if num%2 == 0:
    return('PAR')
  else:
    return('IMPAR')
if __name__ == "__main__":
    uvicorn.run(
        "par_impar:app",
        port = 8004,
        reload= True
    )