from flask import Flask, request, jsonify

app = Flask(__name__)

# Aquí almacenamos los mensajes por local
ordenes = {}

@app.route("/set_order", methods=["POST"])
def set_order():
    data = request.json
    local = data.get("local")
    mensaje = data.get("mensaje")
    ordenes[local] = mensaje
    return jsonify({"status": "ok"})

@app.route("/get_order/<local>")
def get_order(local):
    return jsonify({"mensaje": ordenes.get(local, "")})

@app.route("/clear_order/<local>", methods=["POST"])
def clear_order(local):
    ordenes[local] = ""
    return jsonify({"status": "cleared"})

if __name__ == "__main__":
    app.run()
