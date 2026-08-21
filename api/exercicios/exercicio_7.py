from flask import Flask, jsonify
import json

app = Flask(__name__)

def ler_arquivo():

    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

@app.route("/livros/autor/<autor>", methods=["GET"])
def buscar_livro_por_autor(autor):

    try:
        livros = ler_arquivo()
        autor_buscado = autor.strip().lower()
        
        livros_autor = [
            livro
            for livro in livros 
            if livro["autor"].lower() == autor_buscado
        ]
        
        if livros_autor:
            return jsonify(livros_autor), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

app.run(port=5000, host="localhost", debug=True)