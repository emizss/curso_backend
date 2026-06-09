import uvicorn
from fastapi import FastAPI

app = FastAPI()

#funções
#@app.get("/validar-idade/{idade}/{classificacao}") url dinamica
@app.get("/validar-idade")
def validar_idade(idade: int, classificacao: int):
    print(1) #consegue ver qual processo é esse arquivo python esta rodando
    if idade >= classificacao:
        return "Você pode assistir o filme."
    else:
        return "Você não pode assistir o filme."
#levanta
if __name__ == "__main__":
  uvicorn.run(
    "verificador_idade:app",
    port=8000,
    reload=True
  )
