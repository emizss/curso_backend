import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get('/valida-email')
def valida_email(email: str):
  #recebimento e validacao de dados
  email = email.strip() #removo espacos acidentais


  #processamento
  #1. ver se tem apenas um @
  partes = email.split('@')
  if len(partes) == 2:
    #continuar validando
    #print(partes[0]) = antes do @
    #print(partes[1])
    if len(partes[0]) < 1:
      return 'email invalido'
    dominio = partes[1].split('.')

    qtd_pontos = len(dominio)
    print(qtd_pontos)
    if len(dominio) > 1:
      if len(dominio[0]) <1:
        return 'email invalido: ponto no local errado'
      # if partes[1].endswith('.') == True:
      #   return 'email invalido, nao pode terminar com ponto'
      ultimaP = qtd_pontos-1
      if dominio[ultimaP] == '':
        return 'email invalido, nao pode terminar com ponto'

      return 'email valido'
    else:
      return 'INVALIDOO a parte do dominio precisa ter no minimo 2 partes dividas por ponto'
  else:
    return ('Não tem @')

  #saida
  

if __name__ == "__main__":
  uvicorn.run(
    "valida_email:app",
    port = 80,
    reload = True
  )