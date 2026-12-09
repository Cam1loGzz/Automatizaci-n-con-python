import requests
#usamos api para obtener la info del clima y lo traspasamos a un txt
def get_weather(city, units='metric', api_key='26631f0f41b95fb9f5ac0df9a8f43c92'):
  url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units={units}"
  r = requests.get(url)
  content = r.json()
  #no es mi token, es uno del de la clase, el mio no funcionaba
  with open('resultados/data.txt', 'a') as file:
    for dicty in content['list']:
      file.write(f"{dicty['dt_txt']}, {dicty['main']['temp']}, {dicty['weather'][0]['description']}\n")
  #escribimos los datos en el txt

print(get_weather(city='Santiago'))