from flask import Flask, url_for, request

app = Flask(__name__)

@app.route("/helloworld")
def hello_world():
    return {
        "message": "Olá Mundo!"
    }

@app.route("/project/", methods=['GET', 'POST'])
def project():
    if request.method == 'GET':
        return f"<h1>Fiz um GET</h1>"
    else:
        return f"<h1>Fiz um POST</h1>"
    
    
@app.route("/bemvindo/<usuario>/<int:idade>")
def bemvindo(usuario, idade):
    return {
        "usuario": usuario,
        "idade": idade
    }


with app.test_request_context():
    print(url_for("hello_world", next="/"))
    print(url_for("project"))
    print(url_for("bemvindo", usuario="Pitoco", idade=2))

