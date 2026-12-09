import requests
import json
#url obtenida desde facebook developers
#elimine el id y el token por seguridad
url="https://graph.facebook.com/v27.0/2312312314027141412414214241?fields=link%2Cimages&access_token=rellenar"
response=requests.get(url)
data=(response.text)
print(data)
#obtuvimos la request y convertimos a texto, luego la convertimos a json
data=json.loads(data)
#obtenemos la url de la imagen
image_url=(data['images'][0]['source'])
#request de la imagen 
image_bytes=requests.get(image_url).content
#escribimos el contenido de la imagen 
with open('resultados/image.jpg','wb') as file:
    file.write(image_bytes)