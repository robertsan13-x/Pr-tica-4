from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_NAME = "db-produtos.db"

# Função auxiliar para conectar ao banco
def conectar():
    return sqlite3.connect(DB_NAME)

# ----------------------------
# Rota para listar todos os produtos
# ----------------------------
@app.route("/produtos", methods=["GET"])
def listar_produtos():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM produtos")
    produtos = cur.fetchall()
    con.close()

    lista = [
        {"idproduto": p[0], "descricao": p[1], "precocompra": p[2], "precovenda": p[3], "datacriacao": p[4]}
        for p in produtos
    ]
    return jsonify(lista)

# ----------------------------
# Rota para inserir um produto
# ----------------------------
@app.route("/produtos", methods=["POST"])
def inserir_produto():
    dados = request.get_json()
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO produtos (descricao, precocompra, precovenda) VALUES (?, ?, ?)",
        (dados["descricao"], dados["precocompra"], dados["precovenda"]),
    )
    con.commit()
    con.close()
    return jsonify({"mensagem": "Produto inserido com sucesso!"}), 201

# ----------------------------
# Rota para atualizar um produto
# ----------------------------
@app.route("/produtos/<int:idproduto>", methods=["PUT"])
def atualizar_produto(idproduto):
    dados = request.get_json()
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "UPDATE produtos SET descricao=?, precocompra=?, precovenda=? WHERE idproduto=?",
        (dados["descricao"], dados["precocompra"], dados["precovenda"], idproduto),
    )
    con.commit()
    con.close()
    return jsonify({"mensagem": "Produto atualizado com sucesso!"})

# ----------------------------
# Rota para excluir um produto
# ----------------------------
@app.route("/produtos/<int:idproduto>", methods=["DELETE"])
def excluir_produto(idproduto):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM produtos WHERE idproduto=?", (idproduto,))
    con.commit()
    con.close()
    return jsonify({"mensagem": "Produto excluído com sucesso!"})

# ----------------------------
# Inicialização do servidor
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)
