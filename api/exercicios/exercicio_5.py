from flask import Flask, jsonify
import json

app = Flask(__name__)

def ler_arquivo():

    with open("livros.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

@app.route("/livros/<int:id>", methods=["DELETE"])    
def deletar_livro(id):

    try:
        livros = ler_arquivo()

        for livro in livros:
            if livro["id"]==id:
                livros.remove(livro)
            
                with open("livros.json", "w", encoding="utf-8") as deletar_livro:
                    json.dump(
                        livros,
                        deletar_livro,
                        ensure_ascii=False,
                        indent=4
                    )
                    return jsonify({"Mensagem" : "Livro removido com sucesso"}), 200
                
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

app.run(port=5000, host="localhost", debug=True)