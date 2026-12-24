import requests
from bs4 import BeautifulSoup
import json
from pprint import pprint
import time 
def buscar_vagas(pagina): 
    
    url = f"https://portal.gupy.io/job-search/term=estagio&page={pagina}"
    
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        tag = soup.find('script', id='__NEXT_DATA__')
        texto = tag.string
        data = json.loads(texto)

        vagas = data['props']['pageProps']['initialJobList']['data']
    except requests.exceptions.RequestException as e:
        print(f"Falha de rede: {e}")
        vagas = []
    except AttributeError:
        print("Página sem __NEXT_DATA__ — a Gupy mudou?")
        vagas = []
    except KeyError as e:
        print(f"Caminho até as vagas mudou, chave não encontrada: {e}")
        vagas = []
    return vagas


def mostra_vagas(vagas):
    for i, vaga in enumerate(vagas, start=1):
        print(f"Vaga {i}: {vaga.get('name')} — {vaga.get('careerPageName')} ({vaga.get('city')})\n   {vaga.get('jobUrl')}\n")

todas = []
for pagina in range(1,4):
    vagas = buscar_vagas(pagina)
    todas.extend(vagas)
    time.sleep(3)  # Pausa de 3 segundo entre as requisições para não sobrecarregar o servidor

mostra_vagas(todas)


