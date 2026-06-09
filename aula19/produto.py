from fastapi import APIRouter
from sqlalchemy import create_engine, text
#text passa sql como texto
from pydantic import BaseModel
router = APIRouter(prefix="/produto", tags=["Produtos"])
DATABASE_URL = "postgresql://postgres:123@localhost:5432/loja"