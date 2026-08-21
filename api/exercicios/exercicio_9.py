from flask import Flask, jsonify
import json

app = Flask(__name__)

class AbrirArquivo:
    
    @staticmethod   
    def ler_arquivo():

        with open("livros.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    
    @staticmethod
    def alterar_arquivo(livros, livro):

        with open("livros.json", "w", encoding="utf-8") as alterar:
            json.dump(
                livros,
                alterar,
                ensure_ascii=False,
                indent=4
            )
            return jsonify(livro), 200
        
def verificar_disponibilidade(livro):

    return livro["disponivel"]

@app.route("/livros/<int:id>/emprestar", methods=["POST"])
def emprestar_livro(id):

    try:
        livros = AbrirArquivo.ler_arquivo()
    
        for livro in livros:
            if livro["id"] == id:
                if not verificar_disponibilidade(livro):
                    return jsonify({"Erro" : "Livro não disponivel"}), 409
                livro["disponivel"] = False
                return AbrirArquivo.alterar_arquivo(livros, livro)
        
        return jsonify({"Erro" : "Livro não encontrado ou emprestado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500
    
@app.route("/livros/<int:id>/devolver", methods=["POST"])
def devolver_livro(id):

    try:
        livros = AbrirArquivo.ler_arquivo()

        for livro in livros:
            if livro["id"] == id:
                if verificar_disponibilidade(livro):
                    return jsonify({"Erro" : "Livro ja esta disponivel"}), 409
                livro["disponivel"] = True
                return AbrirArquivo.alterar_arquivo(livros, livro)
        
        return jsonify({"Erro" : "Livro não encontrado ou devolvido"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500
    
app.run(port=5000, host="localhost", debug=True)