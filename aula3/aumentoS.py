import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/aumento/{sal}')
def aumentoS(sal: float):
  nSal = sal
  if sal <= 1500:
    nSal = nSal * (15/100.0) + nSal
    return(f'O seu aumento foi de 15%. Novo salário: {nSal}')
  else:
    nSal = nSal * (10/100.0) + nSal
    return(f'O seu aumento foi de 10%. Novo salário: {nSal}')
if __name__ == "__main__":
    uvicorn.run(
        "aumentoS:app",
        port = 8003,
        reload= True
    )