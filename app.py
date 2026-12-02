from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

# Configuração do Swagger 2.0 no Flasgger
swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "API REST para gerenciamento de chamados de suporte em memória.",
        "version": "1.0.0",
    },
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)

chamados = []
proximo_id = 1


@app.get("/")
def inicio():
    """
    Rota inicial de verificação da API
    ---
    tags:
      - Status
    responses:
      200:
        description: Confirma que a API está em funcionamento.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def cadastrar_chamado():
    """
    Cadastrar um novo chamado
    ---
    tags:
      - Chamados
    parameters:
      - name: body
        in: body
        required: true
        description: Dados do novo chamado a ser criado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Erro ao acessar o sistema
            descricao:
              type: string
              example: Ao tentar fazer login, ocorre erro 500.
            solicitante:
              type: string
              example: Maria Silva
            prioridade:
              type: string
              example: alta
    responses:
      201:
        description: Chamado cadastrado com sucesso.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Erro ao acessar o sistema
            descricao:
              type: string
              example: Ao tentar fazer login, ocorre erro 500.
            solicitante:
              type: string
              example: Maria Silva
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: aberto
    """
    global proximo_id
    dados = request.get_json()
    novo_chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }
    chamados.append(novo_chamado)
    proximo_id += 1
    return jsonify(novo_chamado), 201


@app.get("/chamados")
def listar_chamados():
    """
    Listar todos os chamados cadastrados
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados em memória (retorna array vazio se não houver registros).
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Erro ao acessar o sistema
              descricao:
                type: string
                example: Ao tentar fazer login, ocorre erro 500.
              solicitante:
                type: string
                example: Maria Silva
              prioridade:
                type: string
                example: alta
              status:
                type: string
                example: aberto
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    """
    Consultar um chamado específico pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID numérico do chamado a ser consultado.
    responses:
      200:
        description: Chamado encontrado e retornado com sucesso.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Erro ao acessar o sistema
            descricao:
              type: string
              example: Ao tentar fazer login, ocorre erro 500.
            solicitante:
              type: string
              example: Maria Silva
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado para o ID informado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200
    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """
    Atualizar os dados de um chamado existente
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID numérico do chamado a ser atualizado.
      - name: body
        in: body
        required: true
        description: Campos editáveis do chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Erro ao acessar o sistema (Atualizado)
            descricao:
              type: string
              example: Problema identificado no servidor de autenticação.
            solicitante:
              type: string
              example: Maria Silva
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: urgente
    responses:
      200:
        description: Chamado atualizado com sucesso.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Erro ao acessar o sistema (Atualizado)
            descricao:
              type: string
              example: Problema identificado no servidor de autenticação.
            solicitante:
              type: string
              example: Maria Silva
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: urgente
      404:
        description: Chamado não encontrado para o ID informado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    dados = request.get_json()
    for chamado in chamados:
        if chamado["id"] == id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]
            return jsonify(chamado), 200
    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """
    Excluir um chamado pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID numérico do chamado a ser excluído.
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo na resposta).
      404:
        description: Chamado não encontrado para o ID informado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == id:
            chamados.pop(indice)
            return "", 204
    return jsonify({"mensagem": "Chamado não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)
