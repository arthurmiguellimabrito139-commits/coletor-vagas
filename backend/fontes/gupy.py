import json

import requests
from bs4 import BeautifulSoup


def buscar_vagas(pagina):
    """Busca uma página de vagas da Gupy e devolve (vagas, total)."""
    url = f"https://portal.gupy.io/job-search/term=estagio&page={pagina}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        tag = soup.find('script', id='__NEXT_DATA__')
        texto = tag.string
        data = json.loads(texto)

        vagas = data['props']['pageProps']['initialJobList']['data']
        total = data['props']['pageProps']['initialJobList']['pagination']['total']
    except requests.exceptions.RequestException as e:
        print(f"Falha de rede: {e}")
        vagas = []
        total = 0
    except AttributeError:
        print("Página sem __NEXT_DATA__ — a Gupy mudou?")
        vagas = []
        total = 0
    except KeyError as e:
        print(f"Caminho até as vagas mudou, chave não encontrada: {e}")
        vagas = []
        total = 0
    return vagas, total
