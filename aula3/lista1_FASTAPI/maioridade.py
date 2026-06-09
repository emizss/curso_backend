import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/testar/{idade}')
def testeM(idade):
  if idade >= 18:
    return 'Maior de idade.'
  else:
    return 'Você é menor de idade.'
  
if __name__ =="__main__": 
  uvicorn.run(
    "maioridade:app",
    port=4000, 
    reload=True
  )