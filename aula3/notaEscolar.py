import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/nota-escolar/{nota}')
#temp = float(input('Insira a temperatura: '))
def notaEscolar(nota: float):
  if nota >= 7:
    return('Aprovado')
  elif nota >=5 and nota <= 6.9:
    return('Recuperação')
  else:
    return('Reprovado.')
if __name__ == "__main__":
    uvicorn.run(
        "notaEscolar:app",
        port = 8003,
        reload= True
    )