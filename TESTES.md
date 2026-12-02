# Registro de Testes Manuais - CRUD de Chamados (Swagger UI)

Testes executados sequencialmente através da interface Swagger UI (`/apidocs/`).

---

### Passo 1: Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio (`[]`).
- **Status e resultado observados:** HTTP `200` — Corpo retornado: `[]`
- **Resultado:** Sucesso

---

### Passo 2: Cadastrar dois chamados diferentes
- **Operação executada (Chamado 1):** `POST /chamados`
- **JSON enviado:**
  ```json
  {
    "titulo": "Computador não liga",
    "descricao": "Equipamento da recepção não apresenta sinal de energia.",
    "solicitante": "Ana Souza",
    "prioridade": "alta"
  }
  ```
- **Resultado esperado:** HTTP `201`, ID gerado (`1`) e `status` inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201` — Corpo retornado:
  ```json
  {
    "descricao": "Equipamento da recepção não apresenta sinal de energia.",
    "id": 1,
    "prioridade": "alta",
    "solicitante": "Ana Souza",
    "status": "aberto",
    "titulo": "Computador não liga"
  }
  ```

- **Operação executada (Chamado 2):** `POST /chamados`
- **JSON enviado:**
  ```json
  {
    "titulo": "Sem acesso à internet",
    "descricao": "Rede Wi-Fi desconectando no setor financeiro.",
    "solicitante": "Carlos Lima",
    "prioridade": "media"
  }
  ```
- **Resultado esperado:** HTTP `201`, ID distinto do primeiro (`2`) e `status` inicial `"aberto"`.
- **Status e resultado observados:** HTTP `201` — Corpo retornado:
  ```json
  {
    "descricao": "Rede Wi-Fi desconectando no setor financeiro.",
    "id": 2,
    "prioridade": "media",
    "solicitante": "Carlos Lima",
    "status": "aberto",
    "titulo": "Sem acesso à internet"
  }
  ```
- **Resultado:** Sucesso

---

### Passo 3: Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo os dois registros cadastrados.
- **Status e resultado observados:** HTTP `200` — Array JSON retornado com os chamados de ID `1` e ID `2`.
- **Resultado:** Sucesso

---

### Passo 4: Consultar cada chamado pelo ID
- **Operação executada (Chamado 1):** `GET /chamados/1`
- **Resultado esperado:** HTTP `200` e os dados correspondentes ao chamado `1`.
- **Status e resultado observados:** HTTP `200` — Retornou o objeto do chamado `1`.

- **Operação executada (Chamado 2):** `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e os dados correspondentes ao chamado `2`.
- **Status e resultado observados:** HTTP `200` — Retornou o objeto do chamado `2`.
- **Resultado:** Sucesso

---

### Passo 5: Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
  ```json
  {
    "titulo": "Computador não liga (Fonte queimada)",
    "descricao": "Constatado defeito na fonte de alimentação.",
    "solicitante": "Ana Souza",
    "status": "em andamento",
    "prioridade": "urgente"
  }
  ```
- **Resultado esperado:** HTTP `200`, mesmo ID (`1`) e campos atualizados.
- **Status e resultado observados:** HTTP `200` — Corpo retornado:
  ```json
  {
    "descricao": "Constatado defeito na fonte de alimentação.",
    "id": 1,
    "prioridade": "urgente",
    "solicitante": "Ana Souza",
    "status": "em andamento",
    "titulo": "Computador não liga (Fonte queimada)"
  }
  ```
- **Resultado:** Sucesso

---

### Passo 6: Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP `200` em ambos; chamado `1` atualizado e chamado `2` preservado sem alterações.
- **Status e resultado observados:** HTTP `200` — Chamado `1` exibiu status `"em andamento"` e dados novos; chamado `2` permaneceu intacto com status `"aberto"`.
- **Resultado:** Sucesso

---

### Passo 7: Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo na resposta.
- **Status e resultado observados:** HTTP `204` — Resposta vazia (sem corpo).
- **Resultado:** Sucesso

---

### Passo 8: Consultar o chamado excluído
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`
- **Resultado:** Sucesso

---

### Passo 9: Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado (`id: 2`).
- **Status e resultado observados:** HTTP `200` — Array JSON retornado contendo exclusivamente o registro de ID `2`.
- **Resultado:** Sucesso

---

### Passo 10: Atualizar e excluir um ID inexistente
- **Operação executada (Atualização):** `PUT /chamados/999`
- **JSON enviado:**
  ```json
  {
    "titulo": "Teste inexistente",
    "descricao": "Teste",
    "solicitante": "Teste",
    "status": "aberto",
    "prioridade": "baixa"
  }
  ```
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`

- **Operação executada (Exclusão):** `DELETE /chamados/999`
- **Status e resultado observados:** HTTP `404` — Corpo retornado: `{"mensagem": "Chamado não encontrado"}`
- **Resultado esperado:** HTTP `404` em ambas as operações, sem alterar os registros existentes.
- **Resultado:** Sucesso
