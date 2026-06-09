import uvicorn
from fastapi import FastAPI

app= FastAPI()

@app.get('/calculadora-desconto')
def calculadora_desconto(prec: float, cupom: str):
  if cupom == 'DESCONTO20':
    precN = prec - (20/100.0) * prec
    return precN
  elif cupom == 'DESCONTO10':
    precN = prec - (10/100.0) * prec
    return precN
  else:
    return {"mensagem": f'Cupom não encontrado. Preço: R${prec}'}


if __name__ == "__main__":
  uvicorn.run(
    "calculadora-desconto:app",
    port = 8000,
    reload = True
  )