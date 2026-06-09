import uvicorn
from fastapi import FastAPI
import datetime

app = FastAPI()

@app.get('/valida-campo')
def valida_campo(nome: str, senha: str, email: str, diaN: int, mesN: int, anoN: int):
  nome = nome.title()
  tamS = len(senha)
  email = email.strip()
  ano_atual = datetime.date.today().year

  if tamS != 6:
    return 'Senha inválida. Precisa ter 6 digitos'

  if senha.find('.') > -1 or senha.find(',') > -1 or senha.find('/') > -1 or senha.find('!') > -1:
    return 'Senha inválida. Não pode conter os seguintes caracteres: . , / !'

  if email.find('@') == -1 or email.find('.') == -1 or email.count('@') > 1:
    return 'E-mail inválido. Precisa seguir a estrutura nome@dominio.algumacoisa'

  if diaN > 31 or diaN < 1:
    return 'Esse dia não existe'

  if mesN > 12 or mesN < 1:
    return 'Esse mês não é válido'

  if ano_atual < anoN:
    return 'Ano inválido, não estamos nesse ano ainda hehe'

  return 'Dados válidos! pode cadastrar.'


if __name__ == "__main__":
  uvicorn.run(
    "valida_campo:app",
    port=8000,
    reload=True
  )