import uvicorn
from fastapi import FastAPI

app = FastAPI()
@app.get('/login/{senha}')
def login(senha):
  senha_salva = 'python123'
  if senha == senha_salva:
    return('Acesso permitido.')
  else:
    return('Acesso negado.')
if __name__ == "__main__":
    uvicorn.run(
        "login:app",
        port = 8004,
        reload= True
    )