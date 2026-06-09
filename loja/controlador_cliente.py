from fastapi import APIRouter
#pip install sqlalchemy
from sqlalchemy import create_engine, text
# from pydantic import BaseModel
router = APIRouter(prefix="/cliente", tags=["Clientes"])
from cliente import Cadastro

#inserção no banco "postgresql://usuario:senha@servidor:porta/banco"
DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"
# class Cadastro(BaseModel):
#     nome: str
#     email: str
#     cidade: str

# @router.get('/cadastrar')
# def cadastrar(nome, email, cidade):
@router.post("/cadastrar")
def cadastrar(usuario: Cadastro):
    engine = create_engine(DATABASE_URL)

    try:
        with engine.begin() as conexao: #inicializo a transação
            sql = """INSERT INTO public.cliente
                                (nome_cliente, email, cidade)
                        VALUES ( :nome, :email, :cidade)"""            
            dados = {
                "nome" : usuario.nome,
                "email": usuario.email,
                "cidade": usuario.cidade
            }


            conexao.execute(text(sql), dados)
    except Exception as erro:
        return erro
    engine.dispose()
