import uvicorn
from fastapi import FastAPI

app= FastAPI()

@app.get('/classificador-clima')
def clima(temp: float):
  if temp > 25:
    return 'Está quente, use roupas leves'
  elif temp >= 15:
    return 'O clima está agradável, aproveite o dia!'
  else:
    return 'Está frio, leve um casaco.'
  
if __name__ == "__main__":
  uvicorn.run(
    "classificador_clima:app",
    port = 8000,
    reload = True
  )