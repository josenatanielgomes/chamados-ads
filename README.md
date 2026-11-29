# API de Chamados (Flask)

**Estudante:** José Nataniel Gomes Pereira  
**Instituição:** Universidade Federal do Cariri (UFCA)  
**Atividade:** #2 - Cadastro e Consulta de Chamados  

## Como executar o projeto

1. Sincronize as dependências com `uv`:
   ```bash
   uv sync
   ```
2. Inicie o servidor Flask:
   ```bash
   uv run flask --app app run --debug
   ```

## Endpoints disponíveis

* `GET /` — Verifica se a API está em funcionamento.
* `POST /chamados` — Cadastra um novo chamado em memória e retorna HTTP `201`.
* `GET /chamados` — Lista todos os chamados cadastrados e retorna HTTP `200`.
* `GET /chamados/{id}` — Consulta um chamado pelo identificador inteiro (retorna HTTP `200` ou `404`).

## Exemplo de Cadastro (`POST /chamados`)

**Requisição:**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

**Resposta (`201 Created`):**
```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```
