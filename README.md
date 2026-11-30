# API de Filmes

API REST desenvolvida com Django para gerenciamento de um catálogo de filmes, acompanhada de uma página web que consome a API utilizando `fetch` sem recarregar a página.

## Como rodar

1. `python -m venv venv`
2. `venv\Scripts\activate` (Linux/macOS: `source venv/bin/activate`)
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

Acesse a página principal em `http://127.0.0.1:8000/` e o painel administrativo em `http://127.0.0.1:8000/admin/`.

## Banco de dados e dados de teste

O repositório já inclui o arquivo `db.sqlite3` com as migrações aplicadas, o usuário administrador e 3 filmes cadastrados para teste. Caso queira restaurar ou popular outro banco a partir do zero, também está disponível o arquivo `dados.json` (gerado com `dumpdata`), que pode ser carregado após o `migrate` com `python manage.py loaddata dados.json`.

## Admin

Usuário: `admin`
Senha: `admin123`

## Rotas da API

| Método | URL | Descrição | Respostas |
|--------|-------------------|----------------------|---------------|
| GET | `/api/filmes/` | Lista os filmes | 200 |
| POST | `/api/filmes/` | Cadastra um filme | 201, 400 |
| GET | `/api/filmes/<id>/` | Busca um filme | 200, 404 |
| PUT | `/api/filmes/<id>/` | Altera um filme | 200, 400, 404 |
| DELETE | `/api/filmes/<id>/` | Exclui um filme | 204, 404 |

## Organização do código

- `config/settings.py`: configurações gerais do projeto Django, incluindo o registro do app `filmes`, idioma `pt-br` e fuso horário `America/Sao_Paulo`.
- `config/urls.py`: roteamento principal que conecta o painel administrativo (`/admin/`) e as rotas do app `filmes`.
- `filmes/models.py`: definição do model `Filme` com os campos `titulo` (`CharField`), `diretor` (`CharField`), `ano` (`IntegerField`) e `assistido` (`BooleanField`).
- `filmes/admin.py`: registro do model `Filme` no painel administrativo do Django.
- `filmes/views.py`:
  - `filme_para_dict`: converte uma instância de `Filme` em dicionário Python para serialização em JSON.
  - `filmes`: trata `GET` (lista todos os filmes ordenados por título) e `POST` (valida JSON e campos obrigatórios, criando um novo filme com status `201` ou retornando `400`).
  - `filme_detalhe`: trata `GET` (retorna um filme), `PUT` (atualiza campos enviados) e `DELETE` (remove o registro e retorna `204`), retornando `404` em JSON caso o `id` não exista.
  - `pagina`: renderiza o template HTML da página principal.
- `filmes/urls.py`: mapeia a página inicial (`/`) e os endpoints `/api/filmes/` e `/api/filmes/<int:id>/`.
- `filmes/templates/filmes/index.html`: interface web que consome a API com `fetch` para listar, cadastrar (exibindo mensagens de erro da API), marcar/desmarcar como assistido e excluir filmes.
- `requirements.txt`: lista de dependências do projeto gerada via `pip freeze`.
