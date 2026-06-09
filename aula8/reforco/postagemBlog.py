import uvicorn
from fastapi import FastAPI

app = FastAPI()

dados = {}

@app.get('/blog')
def blog(titulo: str, conteudo: str, autor: str, tags: str):
    postagem = {
        'titulo': titulo,
        'conteudo': conteudo,
        'autor': autor,
        'tags': tags
    }

    problemas = []

    if not (10 <= len(titulo) <= 100):
        problemas.append('O titulo deve ter entre 10 e 100 caracteres')

    if len(conteudo) < 200:
        problemas.append('O conteudo deve ter no minimo 200 caracteres')

    # verificar números no autor
    for c in autor:
        if c.isdigit():
            problemas.append('Nao pode conter numeros no nome do autor')
            break
    lista_tags = tags.split(',')
    if not (1 <= len(lista_tags) <= 5):
        problemas.append('Deve ter entre 1 e 5 tags')

    if len(problemas) > 0:
        return problemas
    else:
        dados[titulo] = postagem
        return 'Postagem concluida!'

if __name__ == "__main__":
    uvicorn.run("postagemBlog:app", port=8007, reload=True)