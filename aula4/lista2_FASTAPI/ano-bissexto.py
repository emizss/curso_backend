import uvicorn
from fastapi import FastAPI

app= FastAPI()

@app.get('/ano-bissexto')
def ano_bissexto(anoA: int):
  if (anoA % 4 == 0 and anoA % 100 != 0) or (anoA % 400 == 0):
        return "Bissexto"
  else:  
    return "Não é bissexto"



if __name__ == "__main__":
  uvicorn.run(
    "ano-bissexto:app",
    port = 8000,
    reload = True
  )