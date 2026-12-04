from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return jsonify(servicio="Reparaciones informaticas", estado="En funcionamiento")

@app.route("/reparaciones")
def reparaciones():
    return jsonify([{"id": 1, "cliente": "Cliente de prueba", "averia": "Pantalla rota"}])
