# API de Chamados (Flask + Flasgger)

API REST desenvolvida em Python com Flask para gerenciamento de chamados em memória, documentada com Swagger 2.0 via Flasgger.

## Instalação e Execução

1. Instale as dependências utilizando o `uv`:
   ```bash
   uv sync
   ```
2. Inicie o servidor Flask:
   ```bash
   uv run flask run
   ```

## Documentação da API

Com o servidor em execução, acesse:
- **Swagger UI:** `http://localhost:5000/apidocs/`
- **Especificação OpenAPI (JSON):** `http://localhost:5000/apispec_1.json`

## Endpoints Disponíveis

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/` | Verifica o status de funcionamento da API |
| `POST` | `/chamados` | Cadastra um novo chamado |
| `GET` | `/chamados` | Lista todos os chamados cadastrados |
| `GET` | `/chamados/{id}` | Consulta um chamado específico pelo ID |
| `PUT` | `/chamados/{id}` | Atualiza os dados de um chamado existente |
| `DELETE` | `/chamados/{id}` | Remove um chamado pelo ID |
