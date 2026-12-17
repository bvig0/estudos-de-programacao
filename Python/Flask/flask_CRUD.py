# python -m flask --app flask_CRUD run --debug
from flask import Flask, jsonify, request
import mysql.connector
from http import HTTPStatus

app = Flask(__name__)

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bvig0",
    database="crud_teste"
)
cursor = conexao.cursor()

# CREATE
@app.route("/usuarios/criar", methods=["POST"])
def criar_usuario():
    nome = request.form["nome"]
    email = request.form["email"]
    idade = request.form["idade"]

    cursor.execute(
        "INSERT INTO usuarios (nome, email, idade) VALUES (%s, %s, %s)", (nome, email, idade)
    )

    conexao.commit()
    return "Usuário cadastrado com sucesso!", HTTPStatus.CREATED


# READ
@app.route("/usuarios/ver-todos", methods=["GET"])
def ver_usuarios():
    cursor.execute("SELECT * FROM usuarios")
    resultado_usuarios = cursor.fetchall()

    return jsonify(resultado_usuarios), HTTPStatus.OK

@app.route("/usuarios/ver-um/<int:id>", methods=["GET"])
def ver_usuario(id):
    cursor.execute(
        "SELECT nome, email, idade FROM usuarios WHERE id = %s", (id,)
        )
    usuario = cursor.fetchone()
    if usuario is None:
        return "Usuário não encontrado", HTTPStatus.NOT_FOUND

    return jsonify(usuario), HTTPStatus.OK

@app.route("/usuarios/atualizar-nome/<int:id>", methods=["PATCH"])
def atualizar_usuario(id):
    nome = request.form["nome"]
    cursor.execute(
        "UPDATE usuarios SET nome = %s WHERE id = %s", (nome, id)
    )

    conexao.commit()
    return "Usuário ATUALIZADO com sucesso!", HTTPStatus.OK

# DELETE
@app.route("/usuarios/deletar/<int:id>", methods=["DELETE"])
def deletar_usuario(id):
    cursor.execute(
        "DELETE FROM usuarios WHERE id = %s", (id,)
    )

    conexao.commit()
    return "Usuário deletado com sucesso!", HTTPStatus.OK