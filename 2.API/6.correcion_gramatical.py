import requests
import json
#obtenemos url, haremos un post por tanto necesitamos parametros que anotamos en data
url="https://api.languagetoolplus.com/v2/check?"
data={
    'text':"informatica",
    'language':'es'
}

r=requests.post(url,data=data)
#la respuesta es un texto y lo pasamos a json y por tanto a un diccionario
result=json.loads(r.text)
#buscamos en el diccionario
print(result['matches'][0]['replacements'][0]['value'])