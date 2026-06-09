from pydantic import BaseModel, Field, EmailStr, field_validator


class Cadastro(BaseModel):
    nome: str = Field(min_length = 3)
    email: str = Field(min_length = 3)
    cidade: EmailStr
    @field_validator("nome")
    def nome_deve_conter_espaco(cls, value: str) -> str:
      if " " not in value:
        raise ValueError("O nome deve conter ao menor um espaço.")
      return value