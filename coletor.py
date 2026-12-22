import requests
from bs4 import BeautifulSoup
import json
from pprint import pprint

url = "https://portal.gupy.io/job-search/term=estagio"

response = requests.get(url , timeout=15)

print(response.status_code)
print(len(response.text))

soup = BeautifulSoup(response.text, 'html.parser')

tag = soup.find('script', id='__NEXT_DATA__')  

texto = tag.string 

data = json.loads(texto)

vagas = data['props']['pageProps']['initialJobList']['data']

print(len(vagas))

chaves = list(vagas[0].keys())

for i,vaga in enumerate(vagas, start=1):
    print(f"Vaga {i}: {vaga.get('name')} {vaga.get('careerPageName')} {vaga.get('city')}\n {vaga.get('jobUrl')}\n")
