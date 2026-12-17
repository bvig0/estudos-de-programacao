from flask import Flask
from flask_jwt_extended import JWTManager

jwt = JWTManager

def create_app():
    app = Flask(__name__)

    @app.route("/")
    def inicio():
        return "Olá!"

    return app