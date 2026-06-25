apikey = ''


tema = 'IA generativa'


import requests
import json


url =  'https://generativelanguage.googleapis.com/v1beta/interactions'


headers = {
    "Content-type": "application/json",
    "x-goog-api-key": apikey
}


data = {
    "model": "gemini-3.1-flash-lite",
    "input": "gere 5 questões em JSON sobre " + tema
}




response = requests.post(
    url,
    headers = headers,
    data = json.dumps(data)
)


resultado = response.json()


texto = resultado['steps'][1]['content'][0]['text']


print(texto)
