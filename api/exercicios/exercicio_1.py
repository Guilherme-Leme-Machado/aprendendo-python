from flask import Flask, jsonify
import json

app = Flask(__name__)

def ler_arquivo():
    
    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

@app.route("/livros", methods=["GET"])
def consultar_livros():

    try:
        livros = ler_arquivo()
        return jsonify(livros), 200
    
    except FileNotFoundError:
        return jsonify("{Arquivo não encontrado}"), 500
    
app.run(port=5000, host="localhost", debug=True)