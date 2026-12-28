import re
from collections import Counter

PALAVRAS_EXCLUIR = []
STOPWORDS = {"de", "da", "do", "em", "e", "a", "o", "estágio", "estagiário", "estagiária", "pessoa"}
NUNCA_EXCLUIR = {"programa", "banco", "talentos", "produto", "produção", "pesquisa", "inovação"}

PALAVRAS_FORTES = [
    # siglas e termos que só existem em TI
    "ti", "software", "programação", "programador", "programadora",
    "desenvolvedor", "desenvolvedora", "developer", "computação",
    "frontend", "backend", "fullstack", "devops", "cloud", "cibersegurança",
    "web", "qa", "bi", "ia",
    # linguagens e ferramentas
    "python", "java", "javascript", "typescript", "react", "sql", "php", "c#",
    # dados (em inglês é quase sempre TI)
    "data", "analytics",
]

PALAVRAS_AMBIGUAS = [
    "desenvolvimento",   # software ✅ / humano, produto, PDI ❌
    "dados",             # ciência de dados ✅ / proteção de dados (LGPD, jurídico) ❌
    "sistemas",          # sistemas de informação ✅ / sistemas de gestão da qualidade ❌
    "tecnologia",        # tecnologia da informação ✅ / tecnologia de alimentos ❌
    "informação",        # segurança da informação ✅ / gestão da informação ❌
    "suporte",           # suporte técnico de TI ✅ / suporte administrativo ❌
    "redes",             # redes de computadores ✅ / redes sociais ❌
    "digital",           # produto digital ✅ / marketing digital ❌
    "inteligência",      # inteligência artificial ✅ / inteligência de mercado ❌
    "segurança",         # segurança da informação ✅ / segurança do trabalho ❌
    "infraestrutura",    # infra de TI ✅ / infra civil ❌
    "engenharia",        # engenharia de software ✅ / engenharia civil ❌
    "ciência",           # ciência da computação ✅ / ciências contábeis ❌
    "automação",         # automação de testes ✅ / automação industrial ❌
]

def preencher_palavras_excluir(vagas):
    candidatas = []
    for vaga in vagas:
        titulo = vaga.get('name', '')
        palavras_vaga = palavras_do_titulo(titulo)
        if comparar_vaga(palavras_vaga, PALAVRAS_AMBIGUAS) and not comparar_vaga(palavras_vaga, PALAVRAS_FORTES):
            for palavra in palavras_vaga:
                if palavra not in PALAVRAS_AMBIGUAS and palavra not in STOPWORDS and palavra not in NUNCA_EXCLUIR and len(palavra) >= 3:
                    candidatas.append(palavra)
    return [palavra for palavra, qtd in Counter(candidatas).items() if qtd >= 2]  

def palavras_do_titulo(titulo):
    """Quebra o título em palavras minúsculas, sem pontuação."""
    palavras = re.findall(r"\w+", titulo.lower())
    return palavras


def comparar_vaga(palavras_vaga, palavras_chave):
    """True se alguma palavra-chave aparece (inteira) nas palavras da vaga."""
    return any(palavra in palavras_vaga for palavra in palavras_chave)


def filtrar_ti_vagas(vagas, excluir):
    """Devolve só as vagas cujo título tem alguma palavra de PALAVRAS_TI."""
    vagas_ti = []

    for vaga in vagas:
        titulo = vaga.get('name', '')
        palavras_vaga = palavras_do_titulo(titulo)
        if comparar_vaga(palavras_vaga, PALAVRAS_FORTES) or (comparar_vaga(palavras_vaga, PALAVRAS_AMBIGUAS) and not comparar_vaga(palavras_vaga, excluir)):
            vagas_ti.append(vaga)
    # Remove vagas que contêm palavras da lista de exclusão
    return vagas_ti

def contar_palavras(vagas):
    """Conta a frequência das palavras nos títulos das vagas."""
    todas_palavras = []
    for vaga in vagas:
        titulo = vaga.get('name', '')
        palavras_vaga = palavras_do_titulo(titulo)
        todas_palavras.extend(palavras_vaga)
    return Counter(todas_palavras).most_common(20)  # Retorna as 20 palavras mais comuns