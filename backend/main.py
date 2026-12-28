import math
import time

from filtros import filtrar_ti_vagas, contar_palavras, preencher_palavras_excluir, PALAVRAS_EXCLUIR
from fontes.gupy import buscar_vagas

def mostra_vagas(vagas):
    """Imprime as vagas numeradas: título — empresa (cidade) e o link."""
    for i, vaga in enumerate(vagas, start=1):
        print(f"Vaga {i}: {vaga.get('name')} — {vaga.get('careerPageName')} ({vaga.get('city')})\n   {vaga.get('jobUrl')}\n")


def main():
    todas, total = buscar_vagas(1)  # a página 1 já diz o total de vagas
    paginas = math.ceil(total / 12)  # 12 vagas por página
    print(f"Total: {total} vagas em {paginas} páginas")

    for pagina in range(2, paginas + 1):
        time.sleep(3)  # pausa ANTES de cada nova requisição, para não sobrecarregar o servidor
        vagas, _ = buscar_vagas(pagina)  # _ = "não vou usar esse valor"
        todas.extend(vagas)

    excluir = PALAVRAS_EXCLUIR + preencher_palavras_excluir(todas)
    vagas_ti = filtrar_ti_vagas(todas, excluir)
    
    mostra_vagas(vagas_ti)
    
    print(excluir)
    
if __name__ == "__main__":
    main()
