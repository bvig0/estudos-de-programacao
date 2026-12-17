# pip install mysql-connector-python
import mysql.connector

def verificar_conexao():
    if conexao.is_connected():
        print("Conectado ao MySQL!")
    else:
        print("Não conectou!")

senha = str(input("Digite a sua senha: "))

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password=senha,
    database="aprendendo_mysql"
)
# Conexão - estabelece a comunicação entre o Python e o servidor MySQL,
# permitindo acessar e interagir com o banco de dados.

cursor = conexao.cursor()
# Cursor - permite enviar comandos SQL ao MySQL Server e recuperar
# os resultados das consultas executadas.

verificar_conexao()

# cursor.execute - Permite executar qualquer código sql.
cursor.execute("SELECT id, nome FROM clientes") 

# cursor.fetchone - Recupera apenas UM registro(linha) por vez.
resultado = cursor.fetchone() # Aqui vai ficar salvo apenas o primeiro registro do comando.
print(resultado)
print(cursor.fetchone()) # Recupera o próximo registro.
print("--------------------")

# cursor.fetchall - Recupera todos os registros restantes da consulta SQL executada anteriormente.
resultado = cursor.fetchall()
print(resultado)
print("--------------------")
# USANDO O FOR
for cliente in resultado:
    print(cliente)
print("--------------------")

# conexao.commit() - Confirma as alterações realizadas no banco de dados.
cursor.execute(
    "INSERT INTO clientes (nome, idade) VALUES (%s, %s)",
    ("Carlos", 21)
)
conexao.commit()

cursor.close()	# Encerra o cursor e libera seus recursos.
conexao.close()	# Encerra a conexão com o servidor MySQL.

verificar_conexao()