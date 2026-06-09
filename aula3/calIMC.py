import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/calIMC/{altura}/{peso}')
def calIMC(altura: float, peso: float):
  imc = peso/(altura*altura)
  if imc < 18.5:
    return(f'Seu IMC é de {imc}. Você está abaixo do peso.')
  if imc >= 18.5 and imc <= 24.9:
    return(f'Seu IMC é de {imc}. Você está no seu peso ideal.')
  if imc >= 25.0 and imc <= 29.9:
    return(f'Seu IMC é de {imc}. Você está levemente acima do peso.')
  if imc >= 30.0:
    return(f'Seu IMC é de {imc}. Você está em algum grau de obesidade.')

if __name__ == "__main__":
    uvicorn.run(
        "calIMC:app",
        port = 8003,
        reload= True
    )