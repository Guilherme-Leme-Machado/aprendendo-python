from flask import Flask, jsonify, request
import json

app = Flask(__name__)

@app.route("/livros", methods = ["GET"])
def consultar_livros():
    
    with open("livros.json", "r") as consultar:
        return jsonify(json.load(consultar))

@app.route("/livros/<int:id>", methods = ["GET"])
def consultar_livro_id(id):

    with open("livros.json", "r") as consultar_id:
        livros = json.load(consultar_id)
    
    for livro in livros:
        if livro["id"] == id:
            return jsonify(livro)
    
    return jsonify({"erro": "Livro não encontrado"}), 404

@app.route("/livros/<int:id>", methods = ["PUT"])
def alterar_livro_id(id):

    livro_alterado = request.get_json()
    with open("livros.json", "r") as livros:
        livros = json.load(livros)

    for livro in livros:
        if livro["id"] == id:
            livro.update(livro_alterado)
            
            with open("livros.json", "w") as alterar:
                json.dump(
                    livros,
                    alterar,
                    ensure_ascii=False,
                    indent=4
                )
            
            return jsonify(livros)
    
    return jsonify({"erro": "Livro não encontrado"}), 404

@app.route("/livros", methods = ["POST"])     
def criar_livro():

    livro_criado = request.get_json()
    with open("livros.json", "r") as livros:
        livros = json.load(livros)
        livros.append(livro_criado)

    with open("livros.json", "w") as criar:
        json.dump(
            livros,
            criar,
            ensure_ascii=False,
            indent=4
        )
    
    return jsonify(livros)

@app.route("/livros/<int:id>", methods = ["DELETE"])
def excluir_livro(id):

    with open("livros.json", "r") as livros:
        livros = json.load(livros)
    
    for livro in livros:
        if livro["id"] == id:
            livros.remove(livro)

            with open("livros.json", "w") as deletar:
                json.dump(
                    livros,
                    deletar,
                    ensure_ascii=False,
                    indent=4
                )
            
            return jsonify(livros)
    
    return jsonify({"erro": "Livro não encontrado"}), 404

app.run(port = 5000, host = "localhost", debug = True)