
import uvicorn
from fastapi import FastAPI

#pip install sqlalchemy
from sqlalchemy import create_engine, text

app = FastAPI()

#inserção no banco "postgresql://usuario:senha@servidor:porta/banco"
DATABASE_URL = "postgresql://postgres:123@localhost:5432/lojinha"

@app.get('/cadastrar')
def cadastrar(nomeFront, valor):
    # validaçõe regra de negócio
    try:
        valor = valor.replace(',', '.')
        valor = float(valor)
    except:
        return 'Valor do produto inválido'
    
    valorTratado = valor
    engine = create_engine(DATABASE_URL)
    try:
        with engine.begin() as con:
            sql = f"""INSERT INTO public.produto
                                (nome, valor)
                        VALUES ( :nomezinho, :valorzinho);"""  
            
            dados = {
                "nomezinho" : nomeFront,
                "valorzinho": valorTratado
            }
            con.execute(text(sql), dados)  
    except Exception as e:
        return e
    engine.dispose()

if __name__ == '__main__':
    uvicorn.run(
        'cadastro_produtoAula:app',
        port=80
    )