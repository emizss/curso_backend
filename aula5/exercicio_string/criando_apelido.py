import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/apelido')
def criando_apelido(nome: str):
    nome = nome.strip()
    partes = nome.split()

    if len(partes) < 2:
        return "erro: Digite nome e sobrenome"

    apelido = "-".join([partes[0], partes[1]])

    return "apelido: ", apelido


if __name__ == "__main__":
    uvicorn.run(
        "criando_apelido:app",
        port=8006,
        reload=True
    )