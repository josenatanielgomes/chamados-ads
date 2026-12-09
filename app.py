import os
import sqlite3
from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

PASTA_INSTANCIA = os.path.join(app.root_path, "instance")
CAMINHO_BANCO = os.path.join(PASTA_INSTANCIA, "chamados.db")
CAMINHO_SCHEMA = os.path.join(app.root_path, "schema.sql")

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
        "description": "API REST para gerenciamento de chamados de suporte com persistência em SQLite.",
        "version": "2.0.0",
    },
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)


def conectar_banco():
    os.makedirs(PASTA_INSTANCIA, exist_ok=True)
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco():
    with conectar_banco() as conexao:
        with open(CAMINHO_SCHEMA, "r", encoding="utf-8") as arquivo:
            conexao.executescript(arquivo.read())
        conexao.commit()


@app.cli.command("init-db")
def init_db_command():
    inicializar_banco()
    print("Banco de dados inicializado.")


def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return False, "Envie um JSON válido no corpo da requisição."
    for campo in campos:
        valor = dados.get(campo)
        if valor is None or not str(valor).strip():
            return False, f"O campo '{campo}' é obrigatório."
    return True, None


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
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo: {type: string, example: Erro ao acessar o sistema}
            descricao: {type: string, example: Ao tentar fazer login ocorre erro 500.}
            solicitante: {type: string, example: Maria Silva}
            prioridade: {type: string, example: alta}
    responses:
      201:
        description: Chamado cadastrado com sucesso.
      400:
        description: Dados inválidos ou campos obrigatórios ausentes.
    """
    dados = request.get_json(silent=True)
    valido, erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if not valido:
        return jsonify({"mensagem": erro}), 400

    with conectar_banco() as conexao:
        cursor = conexao.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status) VALUES (?, ?, ?, ?, 'aberto')",
            (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip()),
        )
        conexao.commit()
        novo_id = cursor.lastrowid
        chamado = conexao.execute("SELECT * FROM chamados WHERE id = ?", (novo_id,)).fetchone()

    return jsonify(dict(chamado)), 201
@app.get("/chamados")
def listar_chamados():
    """
    Listar todos os chamados cadastrados
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados no banco (retorna [] se não houver registros).
    """
    with conectar_banco() as conexao:
        registros = conexao.execute("SELECT * FROM chamados").fetchall()

    return jsonify([dict(item) for item in registros]), 200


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
    responses:
      200:
        description: Chamado encontrado com sucesso.
      404:
        description: Chamado não encontrado.
    """
    with conectar_banco() as conexao:
        chamado = conexao.execute("SELECT * FROM chamados WHERE id = ?", (id,)).fetchone()

    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return jsonify(dict(chamado)), 200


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
      - name: body
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade, status]
          properties:
            titulo: {type: string, example: Erro ao acessar o sistema (Atualizado)}
            descricao: {type: string, example: Problema identificado no servidor.}
            solicitante: {type: string, example: Maria Silva}
            prioridade: {type: string, example: urgente}
            status: {type: string, example: em andamento}
    responses:
      200:
        description: Chamado atualizado com sucesso.
      400:
        description: Dados inválidos.
      404:
        description: Chamado não encontrado.
    """
    dados = request.get_json(silent=True)
    valido, erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade", "status"])
    if not valido:
        return jsonify({"mensagem": erro}), 400

    with conectar_banco() as conexao:
        existente = conexao.execute("SELECT id FROM chamados WHERE id = ?", (id,)).fetchone()
        if existente is None:
            return jsonify({"mensagem": "Chamado não encontrado"}), 404

        conexao.execute(
            "UPDATE chamados SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? WHERE id = ?",
            (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip(), dados["status"].strip(), id),
        )
        conexao.commit()
        atualizado = conexao.execute("SELECT * FROM chamados WHERE id = ?", (id,)).fetchone()

    return jsonify(dict(atualizado)), 200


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
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo).
      404:
        description: Chamado não encontrado.
    """
    with conectar_banco() as conexao:
        cursor = conexao.execute("DELETE FROM chamados WHERE id = ?", (id,))
        conexao.commit()

    if cursor.rowcount == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
