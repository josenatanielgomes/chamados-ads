# Registro de Testes — Persistência em SQLite

Testes executados via Swagger UI (`/apidocs/`) validando a persistência dos dados no SQLite mesmo após reiniciar o servidor Flask.

---

## 1. Cadastro e persistência após reinício da API

- **Requisição:** `POST /chamados`
  ```json
  {
    "descricao": "Ao tentar fazer login ocorre erro 500.",
    "prioridade": "alta",
    "solicitante": "Maria Silva",
    "titulo": "Erro ao acessar o sistema"
  }
  ```
- **Resposta obtida (`201 Created`):**
  ```json
  {
    "descricao": "Ao tentar fazer login ocorre erro 500.",
    "id": 1,
    "prioridade": "alta",
    "solicitante": "Maria Silva",
    "status": "aberto",
    "titulo": "Erro ao acessar o sistema"
  }
  ```
- **Verificação após reiniciar o servidor:** Servidor encerrado (`Ctrl + C`) e iniciado novamente (`flask --app app run`).
- **Consulta (`GET /chamados`) — Resposta (`200 OK`):**
  ```json
  [
    {
      "descricao": "Ao tentar fazer login ocorre erro 500.",
      "id": 1,
      "prioridade": "alta",
      "solicitante": "Maria Silva",
      "status": "aberto",
      "titulo": "Erro ao acessar o sistema"
    }
  ]
  ```

---

## 2. Atualização e persistência após reinício da API

- **Requisição:** `PUT /chamados/1`
  ```json
  {
    "descricao": "Problema identificado no servidor.",
    "prioridade": "urgente",
    "solicitante": "Maria Silva",
    "status": "em andamento",
    "titulo": "Erro ao acessar o sistema (Atualizado)"
  }
  ```
- **Resposta obtida (`200 OK`):**
  ```json
  {
    "descricao": "Problema identificado no servidor.",
    "id": 1,
    "prioridade": "urgente",
    "solicitante": "Maria Silva",
    "status": "em andamento",
    "titulo": "Erro ao acessar o sistema (Atualizado)"
  }
  ```
- **Verificação após reiniciar o servidor:** Servidor reiniciado e consultado via `GET /chamados/1`.
- **Resposta obtida (`200 OK`):** Os dados atualizados e o `id: 1` permaneceram salvos no banco.

---

## 3. Isolamento entre registros (alterar/excluir sem afetar outros)

- **Ação:** Cadastrado um segundo chamado (`POST /chamados`), gerando o `id: 2`:
  ```json
  {
    "descricao": "Solicitação de acesso remoto.",
    "id": 2,
    "prioridade": "media",
    "solicitante": "João Pereira",
    "status": "aberto",
    "titulo": "Configuração de VPN"
  }
  ```
- **Verificação (`GET /chamados`):** Atualizações e exclusão aplicadas ao chamado `1` não modificaram os dados do chamado `2`.

---

## 4. Exclusão e persistência após reinício da API

- **Requisição:** `DELETE /chamados/1`
- **Resposta obtida:** `204 No Content` (corpo vazio).
- **Verificação após reiniciar o servidor:** Servidor reiniciado e consultado via `GET /chamados/1`.
- **Resposta obtida (`404 Not Found`):**
  ```json
  {
    "mensagem": "Chamado nao encontrado"
  }
  ```
- **Listagem (`GET /chamados`):** Retornou apenas o chamado `2`, confirmando que a exclusão persistiu e afetou somente o ID informado.

---

## 5. Operações com IDs inexistentes

- **Consulta (`GET /chamados/9999`) — Resposta (`404 Not Found`):**
  ```json
  {
    "mensagem": "Chamado nao encontrado"
  }
  ```
- **Atualização (`PUT /chamados/9999`) — Resposta (`404 Not Found`):**
  ```json
  {
    "mensagem": "Chamado nao encontrado"
  }
  ```
- **Exclusão (`DELETE /chamados/9999`) — Resposta (`404 Not Found`):**
  ```json
  {
    "mensagem": "Chamado nao encontrado"
  }
  ```
