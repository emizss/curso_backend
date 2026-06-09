import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/fraseC')
def frase_completa(frase:str):
  resultado = []
  fraseU = frase.upper()
  cont = fraseU.count('E')

  vogais = ['A','E','I','O','U','Á','É','Í','Ó','Ú']
  resultado.append('Frase: '+ fraseU)
  resultado.append(f'Qtd e: {cont} ')
  frase_modificada = fraseU
  for v in vogais:
    frase_modificada = frase_modificada.replace(v, '*')

  resultado.append("Sem vogais: " + frase_modificada)
  if len(resultado) !=0:
    return resultado
  
  return resultado
if __name__ == "__main__":
  uvicorn.run(
    "frase_completa:app",
    port = 8006,
    reload = True
  )