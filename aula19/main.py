import uvicorn
from fastapi import FastAPI
from produto import router as produto_router
#from marca import router as marca_router

app = FastAPI()

app.include_router(produto_router)
# app.include_router(marca_router)


if __name__ == '__main__':
  uvicorn.run(
    'main:app',
    port = 80,
    reload = True
  )