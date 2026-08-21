from flask import Flask, jsonify, request
import json

app = Flask(__name__)

def ler_arquivo():

    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
    
def validar_livro(livro):

    if livro is None:
        return jsonify({"Erro" : "JSON Invalido"}), 400
    
    if any(valor.strip() == "" for valor in livro.values()):
        return jsonify({"Erro" : "Campos vazios não é aceitavel"}), 400
    
    return None
    
@app.route("/livros/<int:id>", methods=["PATCH"])
def alterar_livro(id):

    try:
        livro_alterado = request.get_json()
        erro = validar_livro(livro_alterado)

        if erro:
            return erro

        livros = ler_arquivo()
        for livro in livros:
            if livro["id"] == id:
                livro.update(livro_alterado)
            
                with open("livros.json", "w", encoding="utf-8") as alterar:
                    json.dump(
                        livros,
                        alterar,
                        ensure_ascii=False,
                        indent=4
                    )
                    return jsonify(livro), 200
                
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

app.run(port=5000, host="localhost", debug=True)