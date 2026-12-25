import requests
from bs4 import BeautifulSoup
import json
import time 
import math
import re

def palavras_do_titulo(titulo):
    palavras = re.findall(r"\w+", titulo.lower())
    return palavras

def filtrar_ti_vagas(vagas):
    vagas_ti = []
    for vaga in vagas:
        titulo = vaga.get('name', '')
        palavras_vaga = palavras_do_titulo(titulo)
        if comparar_vaga(palavras_vaga, PALAVRAS_TI):
            vagas_ti.append(vaga)
    return vagas_ti

def comparar_vaga(palavras_vaga, palavras_chave):
    return any(palavra in palavras_vaga for palavra in palavras_chave)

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


def mostra_vagas(vagas):
    for i, vaga in enumerate(vagas, start=1):
        print(f"Vaga {i}: {vaga.get('name')} — {vaga.get('careerPageName')} ({vaga.get('city')})\n   {vaga.get('jobUrl')}\n")


todas, total = buscar_vagas(1)  # a página 1 já diz o total de vagas
paginas = math.ceil(total / 12)  # 12 vagas por página
print(f"Total: {total} vagas em {paginas} páginas")

for pagina in range(2, paginas + 1):
    time.sleep(3)  # pausa ANTES de cada nova requisição, para não sobrecarregar o servidor
    vagas, _ = buscar_vagas(pagina)  # _ = "não vou usar esse valor"
    todas.extend(vagas)

PALAVRAS_TI = ["ti", "dados", "software", "desenvolvimento", "python", ...]
mostra_vagas(filtrar_ti_vagas(todas))
