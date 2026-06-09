#dependencias
#o import direto importa tudo, não apenas uma parte 

import uvicorn #pip install uvicorn
from fastapi import FastAPI #pip install fastapi

#só () para executar a funcao. por PADRAO se usa a variavel APP, mas pode ter outro nome
#@app. para fazer referencia a variavel
#def = define funcao

app = FastAPI() #criando a aplicação em memória

@app.get("/saudar/{nomeC}")
def nome(nomeC):
  saudacao = f"seu nome é {nomeC}"
  print(saudacao)
  return saudacao

@app.get("/temperatura/{temp}")
def avaliaTemp(temp):
  temperatura = float(temp)
  if temperatura > 35:
    return('Muito quente.')
  elif temperatura >=20 and temperatura <=35:
    return('Agradavel.')
  elif temperatura <20:
    return('Frio.')

@app.get("/") #rota/caminho
def home():
  print('oiiiiiiiiii')
  nome("emi")
  return 'teste' #o que vai para o cliente

if __name__ =="__main__": #testa se é execução padrão pyhton
  uvicorn.run(
    "meu-primeiro-app-web:app",
    port=4000, #cuidado ao usar a porta 80
    reload=True
  )