import requests

r=requests.get('https://newsapi.org/v2/everything?qInTitle=stock%20market&from=2026-12-06&to=2026-12-07&sortBy=popularity&language=en&apiKey=9b12be45be164c87a5a5f049e7b36af4')
content=r.json()
articulos=content['articles']
for articulo in articulos:
    print(f"TITULO:{articulo['title']}\n Descripción:{articulo['description']}\n")

def get_news(country,api_key='9b12be45be164c87a5a5f049e7b36af4'):
    url=f"https://newsapi.org/v2/top-headlines?country={country}&apiKey={api_key}"
    r=requests.get(url)
    content=r.json()
    articulos=content['articles']
    resultados=[]
    for articulo in articulos:
        resultados.append(f"TITULO:{articulo['title']}\n Descripción:{articulo['description']}\n")
    return resultados

print(get_news(country='us'))