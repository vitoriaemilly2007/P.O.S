from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False

@app.route("/mensagens", methods=["GET"])
def listar_mensagens():
    return jsonify({
        "mensagens": [
            "Primeira mensagem",
            "testando"
        ]
    })