# Coletor de Vagas

Pipeline de dados em Python que coleta vagas de **estágio** no portal da [Gupy](https://portal.gupy.io) e filtra as vagas de **TI**.

O projeto percorre as páginas de resultados, extrai os dados de cada vaga e aplica um filtro por palavras-chave para separar as vagas de tecnologia das demais.

## Como funciona

```
Extrair                      Transformar                           Mostrar
───────                      ───────────                           ───────
portal da Gupy  ──►  lista de vagas  ──►  filtro de TI  ──►  vagas no terminal
(várias páginas)     (JSON da página)     (palavras-chave)
```

1. **Coleta** (`fontes/gupy.py`): baixa cada página de resultados com `requests`, encontra a tag `<script id="__NEXT_DATA__">` com BeautifulSoup e lê o JSON que a página já traz embutido.
2. **Paginação** (`main.py`): a primeira página informa o total de vagas; o programa calcula quantas páginas existem e busca as demais, com **3 segundos de pausa** entre as requisições.
3. **Filtro** (`filtros.py`): cada título é quebrado em palavras inteiras (sem pontuação, em minúsculas) e comparado com três listas:
   - **palavras fortes**: só aparecem em TI (`ti`, `software`, `python`, `devops`...). A vaga entra direto.
   - **palavras ambíguas**: podem ou não ser de TI (`desenvolvimento`, `dados`, `sistemas`...). A vaga entra só se não tiver nenhuma palavra de exclusão.
   - **palavras de exclusão**: uma lista manual somada a uma lista gerada automaticamente. O programa analisa as vagas que só passaram por palavras ambíguas e sugere as palavras que se repetem nelas (ex.: `civil`, `saúde`).
4. **Saída**: as vagas aprovadas são impressas numeradas, com título, empresa, cidade e link.

Erros de rede, mudanças na estrutura da página e chaves ausentes no JSON são tratados: o programa avisa o problema e continua, sem quebrar.

## Estrutura de pastas

```
coletor-vagas/
├── backend/
│   ├── main.py              # ponto de entrada: paginação, filtro e exibição
│   ├── filtros.py           # listas de palavras e funções do filtro de TI
│   ├── requirements.txt     # dependências do Python
│   └── fontes/              # um módulo por site de vagas
│       ├── __init__.py
│       └── gupy.py          # coleta das vagas na Gupy
├── .gitignore
└── README.md
```

A pasta `fontes/` foi pensada para receber outros sites no futuro, um arquivo por fonte.

## Instalação

Pré-requisito: **Python 3** (desenvolvido com Python 3.14).

```bash
git clone https://github.com/arthurmiguellimabrito139-commits/coletor-vagas.git
cd coletor-vagas

# criar o ambiente virtual
python -m venv venv

# ativar o ambiente virtual
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux / macOS:
source venv/bin/activate

# instalar as dependências
pip install -r backend/requirements.txt
```

## Como rodar

Com o ambiente virtual ativo, rode a partir da pasta `backend`:

```bash
cd backend
python main.py
```

A coleta leva cerca de 30 segundos, por causa das pausas entre as páginas.

## Exemplo de saída

Vagas de TI de uma execução real (links encurtados):

```
Total: 100 vagas em 9 páginas
Vaga 1: Estágio em Setor de Desenvolvimento, Dados e Portfólio de TI — Oportunidades Petros (Rio de Janeiro)
   https://petros.gupy.io/job/eyJqb2JJZCI6...?jobBoardSource=gupy_portal

Vaga 2: Estágio em Tecnologia | Infraestrutura e Redes — Grupo MAG (Rio de Janeiro)
   https://grupomag.gupy.io/job/eyJqb2JJZCI6...?jobBoardSource=gupy_portal

Vaga 3: Estágio em TI  — CNA Idiomas (Rio de Janeiro)
   https://cnaidiomas.gupy.io/job/eyJqb2JJZCI6...?jobBoardSource=gupy_portal
```

<!-- ============================================================
     ESPAÇO PARA O PRINT
     1. Salve a imagem em uma pasta docs/ (ex.: docs/print-terminal.png)
     2. Apague este comentário e descomente a linha abaixo
     ============================================================ -->
<!-- ![Saída do coletor no terminal](docs/print-terminal.png) -->

## Tecnologias

- **Python 3**
- **requests**: requisições HTTP
- **BeautifulSoup 4**: leitura do HTML e localização do JSON embutido
- **json**, **re**, **collections.Counter**, **math**, **time**: biblioteca padrão do Python
- **Git / GitHub**: versionamento

## Boas práticas de coleta

- O `robots.txt` da Gupy foi verificado antes da coleta.
- Pausa de 3 segundos entre requisições, para não sobrecarregar o servidor.
- Sem login e sem acesso a áreas restritas: apenas páginas públicas.
- Credenciais e tokens ficam em um arquivo `.env`, que está no `.gitignore` e nunca vai para o repositório.

## Próximos passos

- [ ] Salvar as vagas e a configuração do filtro em arquivos **JSON** (`areas.json`, `vagas.json`)
- [ ] Guardar as vagas em **banco de dados**: SQLite primeiro, depois PostgreSQL em uma VM no Azure
- [ ] Remover vagas **duplicadas** e identificar apenas as **vagas novas** de cada execução
- [ ] Enviar as vagas novas por um **bot no Telegram**
- [ ] Rodar **automaticamente todo dia** na VM, com `cron`
- [ ] Vários usuários no Telegram, cada um escolhendo sua área e cidade (`/area`, `/cidade`)
- [ ] Filtros para **outras áreas** além de TI
- [ ] Coletar vagas de **outros sites** além da Gupy
- [ ] API com FastAPI, front-end em React e dashboard

## Autor

Arthur, estudante de Ciência da Computação na UFG.
