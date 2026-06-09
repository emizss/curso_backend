import uvicorn
from fastapi import FastAPI

from controlador_marca import router as marca_router
from controlador_produto import router as produto_router
from controlador_cliente import router as cliente_router
from controlador_pedido import router as pedido_router

app = FastAPI()

app.include_router(marca_router)
app.include_router(produto_router)
app.include_router(cliente_router)
app.include_router(pedido_router)




if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        port = 80,
        reload = True
    )
