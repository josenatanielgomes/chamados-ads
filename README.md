# API de Chamados

API REST desenvolvida com Flask e SQLite para gerenciamento de chamados de suporte.

## Como executar

1. Inicialize o banco de dados:
   ```bash
   flask --app app init-db
   ```
2. Inicie o servidor:
   ```bash
   python app.py
   ```
3. Acesse a documentação interativa no navegador:
   - `http://127.0.0`

## Regras de Validação e Respostas de Erro

As validações estão centralizadas no módulo `validacao.py`:

- **Campos obrigatórios no cadastro (`POST /chamados`):** `titulo`, `descricao`, `solicitante` e `prioridade` (`status` é definido automaticamente como `aberto` e `id` é gerado pelo banco).
- **Campos obrigatórios na atualização (`PUT /chamados/<id>`):** `titulo`, `descricao`, `solicitante`, `prioridade` e `status`.
- **Regras de formato:** Todos os campos devem ser do tipo texto (`string`), não nulos (`null`) e não podem ser vazios ou conter apenas espaços. Campos extras não são permitidos.
- **Valores permitidos:**
  - `prioridade`: `baixa`, `media`, `alta`
  - `status`: `aberto`, `em_andamento`, `fechado`
- **Erros padronizados:**
  - **HTTP 400 (Dados inválidos):** Retorna `{"message": "Dados inválidos.", "errors": {...}}` sem alterar o banco de dados.
  - **HTTP 404 (Não encontrado):** Retorna `{"message": "Chamado não encontrado"}` nas operações `GET`, `PUT` e `DELETE` para IDs inexistentes.
