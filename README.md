# API de Chamados (Flask + SQLite + Flasgger)

API REST desenvolvida em Python com Flask para gerenciamento de chamados com persistência em banco de dados SQLite e documentação interativa via Flasgger.

## Requisitos

- Python 3.12 ou superior
- [uv](https://astral.sh)

## Instalação e Execução

1. Clone o repositório e entre na pasta do projeto:
   ```bash
   git clone https://github.com
   cd chamados-ads
   ```

2. Instale as dependências com `uv`:
   ```bash
   uv sync
   ```

3. Inicialize o banco de dados SQLite (`instance/chamados.db`):
   ```bash
   uv run flask --app app init-db
   ```
   O comando utiliza `CREATE TABLE IF NOT EXISTS` no `schema.sql`, criando o banco caso não exista sem apagar registros já salvos.

4. Inicie a API:
   ```bash
   uv run flask --app app run
   ```

## Documentação Swagger

Com o servidor rodando, acesse:

- **Swagger UI:** http://localhost:5000/apidocs/
- **Especificação JSON:** http://localhost:5000/apispec_1.json

## Endpoints

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está online |
| `POST` | `/chamados` | Cadastra um novo chamado (`201`) |
| `GET` | `/chamados` | Lista todos os chamados (`200`) |
| `GET` | `/chamados/<id>` | Consulta um chamado por ID (`200` ou `404`) |
| `PUT` | `/chamados/<id>` | Atualiza um chamado existente (`200` ou `404`) |
| `DELETE` | `/chamados/<id>` | Remove um chamado pelo ID (`204` ou `404`) |

## Exemplos de JSON

### Cadastro (`POST /chamados`)

Requisição:
```json
{
  "titulo": "Erro ao acessar o sistema",
  "descricao": "Ao tentar fazer login, ocorre erro 500.",
  "solicitante": "Maria Silva",
  "prioridade": "alta"
}
```

Resposta (`201 Created`):
```json
{
  "id": 1,
  "titulo": "Erro ao acessar o sistema",
  "descricao": "Ao tentar fazer login, ocorre erro 500.",
  "solicitante": "Maria Silva",
  "prioridade": "alta",
  "status": "aberto"
}
```

### Atualização (`PUT /chamados/<id>`)

Requisição:
```json
{
  "titulo": "Erro ao acessar o sistema (Atualizado)",
  "descricao": "Problema identificado no servidor de autenticação.",
  "solicitante": "Maria Silva",
  "prioridade": "urgente",
  "status": "em andamento"
}
```

Resposta (`200 OK`):
```json
{
  "id": 1,
  "titulo": "Erro ao acessar o sistema (Atualizado)",
  "descricao": "Problema identificado no servidor de autenticação.",
  "solicitante": "Maria Silva",
  "prioridade": "urgente",
  "status": "em andamento"
}
```
