from flask import Flask, jsonify
import json

app = Flask(__name__)

def ler_arquivo():

    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

@app.route("/livros/<int:id>", methods=["GET"]) 
def consultar_livro_por_id(id):

    try:
        livros = ler_arquivo()
        
        for livro in livros:
            if livro["id"]==id:
                return jsonify(livro), 200
        
        return jsonify({"erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"erro" : "Arquivo não encontrado"}), 500
    
app.run(port=5000, host="localhost", debug=True)