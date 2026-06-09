import uvicorn
from fastapi import FastAPI

app= FastAPI()

@app.get('/classificador-frutas')
def classificador_frutas(fruta):
  if fruta == 'banana' or fruta == 'morango':
    if fruta == 'banana':
      return('A banana é uma das frutas mais consumidas no mundo!')
    if fruta == 'morango':
      return('O morango na verdade não é uma fruta e sim um pseudofruto!')
  else:
    return('Não conheço essa fruta, mas tenho certeza que é deliciosa!')
  
if __name__ == "__main__":
  uvicorn.run(
    "classificador-frutas:app",
    port = 8000,
    reload = True
  )