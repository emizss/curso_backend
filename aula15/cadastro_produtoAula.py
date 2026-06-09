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


    #crio a conexao
    engine = create_engine(DATABASE_URL)


    try:
        with engine.begin() as con: #inicializo a transação
            sql = """INSERT INTO public.produto
                                (nome, valor)
                        VALUES ( :nomezinho, :valorzinho)"""            
            dados = {
                "nomezinho" : nomeFront,
                "valorzinho": valorTratado
            }
            con.execute(text(sql), dados)
    except Exception as e:
        return e
    engine.dispose()


@app.get('/deletar')
def deletar(id:int):
    #crio a conexao
    engine = create_engine(DATABASE_URL)


    try:
        with engine.begin() as con: #inicializo a transação
            sql = """DELETE FROM public.produto
	                    WHERE id = :id"""            
            dados = {
                "id" : id
            }
            con.execute(text(sql), dados)
            return 'Apagado com sucesso'
    except Exception as e:
        return e
    engine.dispose()


@app.get('/atualizar')
def atualizar(id:int, valor, nome):
    #crio a conexao
    engine = create_engine(DATABASE_URL)


    try:
        with engine.begin() as con: #inicializo a transação
            sql = f"""UPDATE public.produto
	                    SET nome = :nomeNovo, valor=:valorNovo
                        WHERE id=:id
	                """            
            dados = {
                "nomeNovo" : nome,
                "valorNovo" : valor,
                'id': id
            }
            con.execute(text(sql), dados)
            return 'atualizado com sucesso'
    except Exception as e:
        return e
    engine.dispose()


@app.get("/buscar/{id}")
def buscar(id: int):
    engine = create_engine(DATABASE_URL)
    try:
        with engine.connect() as con:
            sql = """
                    SELECT id, nome, valor FROM produto 
                    WHERE id = :id
                  """
            dados = {
                "id": id
            }
            resultado = con.execute(text(sql), dados)
            produto = resultado.fetchone()
            return produto._mapping #atalho mas tem problemas 
            
    except:
        return "erro no banco"


@app.get('/listar')
def listar():
    engine = create_engine(DATABASE_URL)
    try:
        with engine.connect() as con:
            sql = """
                    SELECT id, nome, valor FROM produto 
                  """
            resultado = con.execute(text(sql))

            linhas_do_banco = resultado.fetchall() #Agora pegar todos
            produtos = []
            # for linha in linhas_do_banco:
            #     produto = {
            #         "id": linha[0],
            #         "preco": linha[2],
            #         "nome": linha[1] 
            #     }
            for linha in linhas_do_banco:
                produto = {
                    "id": linha[0],
                    "preco": linha[2],
                    "nome": linha[1] 
                }
                produtos.append(produto)
            return produtos 
            
    except:
        return "erro no banco"

#iniciar a aplicação
if __name__ == '__main__':
    uvicorn.run(
        'cadastro_produto:app',
        port=80,
        reload=True
    )
