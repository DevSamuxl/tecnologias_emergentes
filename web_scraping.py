import requests 
from bs4 import BeautifulSoup

def scraping():
    """
    realiza el scrapeo de las peliculas mas taquilleras de la historia
    """
    url: 'https://www.sensacine.com/noticias/cine/noticia-1000013021/'

    response = requests.get(url)



    
    soup = BeautifulSoup(response.text, 'html.parser')


    for item in soup.find_all("h2", class_="bo-h2"):
        print(item.text)