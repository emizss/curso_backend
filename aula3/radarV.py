import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/radarV/{velocidade}')
def aumenradarV(velocidade: float):
  multa = velocidade - 80;
  if velocidade > 80:
    multa = multa * 5;
    return(f'Você ultrapassou a velocidade 80Km/h... MULTA A PAGAR R${multa}')
  else:
    return('Dentro do limite!')
if __name__ == "__main__":
    uvicorn.run(
        "radarV:app",
        port = 8003,
        reload= True
    )