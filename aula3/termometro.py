import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/termometro/{temp}')
#temp = float(input('Insira a temperatura: '))
def termometro(temp:float):
    if temp > 35:
        return('Muito quente.')
    elif temp >=20 and temp <=35:
        return('Agradavel.')
    elif temp <20:
        return('Frio.')
    
if __name__ == "__main__":
    uvicorn.run(
        "termometro:app",
        port = 8003,
        reload= True
    )