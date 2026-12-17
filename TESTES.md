# Registro de Testes Manuais — Validação e Respostas de Erro

Os testes abaixo foram executados via Swagger UI (`/apidocs/`).

| Cenário | Requisição Realizada | Resultado Esperado | Resultado Observado |
| :--- | :--- | :--- | :--- |
| **Cadastro válido** | `POST /chamados` com `{"titulo": "Erro no login", "descricao": "Tela trava ao entrar", "solicitante": "João", "prioridade": "alta"}` | Status `201`, ID gerado automaticamente e `status: "aberto"` | Status `201` retornado com `id: 1` e `status: "aberto"` |
| **Campo obrigatório ausente** | `POST /chamados` sem o campo `titulo` | Status `400` com `"titulo": "Campo obrigatório."` em `errors` | Status `400` com `{"message": "Dados inválidos.", "errors": {"titulo": "Campo obrigatório."}}` |
| **Campo nulo (`null`)** | `POST /chamados` com `"descricao": null` | Status `400` identificando campo nulo | Status `400` com `"descricao": "O campo não pode ser nulo."` |
| **Tipo incorreto** | `POST /chamados` com `"titulo": 12345` | Status `400` identificando tipo inválido (deve ser texto) | Status `400` com `"titulo": "O campo deve ser um texto."` |
| **Texto vazio ou só espaços** | `POST /chamados` com `"solicitante": "   "` | Status `400` identificando texto vazio | Status `400` com `"solicitante": "O campo não pode ser vazio ou conter apenas espaços."` |
| **Campo extra não permitido** | `POST /chamados` enviando `"id": 99` ou `"status": "fechado"` | Status `400` recusando campo extra | Status `400` com `"id": "Campo não permitido nesta operação."` |
| **Prioridade inválida** | `POST /chamados` com `"prioridade": "urgente"` ou `"Alta"` | Status `400` informando valores aceitos | Status `400` com `"prioridade": "Use um dos seguintes valores: baixa, media, alta."` |
| **Status inválido na atualização** | `PUT /chamados/1` com `"status": "resolvido"` | Status `400` informando valores aceitos | Status `400` com `"status": "Use um dos seguintes valores: aberto, em_andamento, fechado."` |
| **Mais de um campo inválido** | `POST /chamados` sem `titulo` e com `"prioridade": "urgente"` | Status `400` listando ambos os erros em `errors` | Status `400` retornando ambos os campos detalhados dentro de `errors` |
| **Atualização válida** | `PUT /chamados/1` com todos os campos válidos e `"status": "em_andamento"` | Status `200` e JSON com dados atualizados | Status `200` com todos os campos atualizados no banco |
| **GET, PUT e DELETE de ID inexistente** | `GET /chamados/999`, `PUT /chamados/999` (válido) e `DELETE /chamados/999` | Status `404` com `{"message": "Chamado não encontrado"}` | Status `404` com `{"message": "Chamado não encontrado"}` nas três rotas |
| **POST ou PUT recusado (integridade)** | `GET /chamados` após tentativas de `POST` e `PUT` com erro `400` | Banco permanece sem cadastrar ou alterar registros inválidos | Nenhum registro inválido foi inserido ou alterado no SQLite |
