from flask import Flask, jsonify, request
import json

app = Flask(__name__)

def ler_arquivo():

    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def validar_livro(livro):

    if livro is None:
        return jsonify({"Erro" : "JSON Invalido"}), 400
       
    if "titulo" not in livro or "autor" not in livro:
        return jsonify({"Erro" : "Modelo jSON não aceito. Campos obrigatorios: titulo, autor"}), 400
    
    if livro["titulo"].strip() == "" or livro["autor"].strip() == "":
        return jsonify({"Erro" : "Campos vazios não é aceitavel"}), 400
    
    return None
    
@app.route("/livros/<int:id>", methods=["PUT"])    
def alterar_livro(id):

    try:
        livro_criado = request.get_json()
        validar = validar_livro(livro_criado)

        if validar:
            return validar
        
        livros = ler_arquivo()
        for indice, livro in enumerate(livros):
            if livro["id"]==id:
                livros[indice] = {"id" : id, **livro_criado}
        
                with open("livros.json", "w", encoding="utf-8") as alterar:
                    json.dump(
                        livros,
                        alterar,
                        ensure_ascii=False,
                        indent=4
                    )
                    return jsonify(livros[indice]), 200
                
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500
    
app.run(port=5000, host="localhost", debug=True)