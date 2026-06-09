import uvicorn
from fastapi import FastAPI
from produto import router as produto_router


app = FastAPI()

app.include_router(produto_router)



if __name__ == '__main__':
    uvicorn.run(
        'main:app',
        port = 80,
        reload = True
    )
