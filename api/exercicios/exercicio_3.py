from flask import Flask, jsonify, request
import json

app = Flask(__name__)

def ler_arquivo():

    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
    
def validar_livro(livro):

    if livro is None:
        return jsonify({"Erro" : "A Requisição não é um json"}), 400
    
    if "titulo" not in livro or "autor" not in livro:
        return jsonify({"Erro" : "Modelo JSON não aceitavel. Campo obrigatorio autor, titulo"}), 400
            
    if livro["titulo"].strip() == "" or livro["autor"].strip() == "":
        return jsonify({"Erro" : "Campos vazios não é aceitavel"}), 400
    
    return None
    
@app.route("/livros", methods=["POST"])    
def cadastrar_livro():

    try:
        livro_criado = request.get_json()
        validar = validar_livro(livro_criado)

        if validar:
            return validar
        
        livros = ler_arquivo()
        maior_id = max((livro["id"] for livro in livros), default=0)
        livro_criado = {
            "id" : maior_id + 1,
            **livro_criado
        }
        livros.append(livro_criado)

        with open("livros.json", "w", encoding="utf-8") as cadastrar_livro:
            json.dump(
                livros,
                cadastrar_livro,
                ensure_ascii=False,
                indent=4
            )

            return jsonify(livro_criado), 201

    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo Não Encontrado"}), 500

app.run(port=5000, host="localhost", debug=True)