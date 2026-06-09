import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/frete')
def frete_prec(estado: str, valor):
  valor_frete = 25;
  estado = estado.lower().strip()
  try:
    valor: int = float(valor.replace(',', '.'))
  except:
    return 'Número inválido'
  
#processamento
  if estado == 'sp':
    valor_frete = 200
  if estado == 'rj':
    valor_frete = 15
  #saida
  return f"Total a pagar: R$ {valor_frete + valor} ";


if __name__ == "__main__":
  uvicorn.run(
    "frete:app",
    port = 8000,
    reload = True
  )