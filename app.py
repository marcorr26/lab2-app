from flask import Flask, jsonify
import socket
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>¡Hola! Mi aplicación está corriendo en la nube</h1>"

@app.route("/info")
def info():
    return jsonify(
        hostname=socket.gethostname(),
        ip_privada=socket.gethostbyname(socket.gethostname()),
        fecha=datetime.datetime.now().isoformat(),
    )

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    # 0.0.0.0 = acepta conexiones desde fuera de la VM
    app.run(host="0.0.0.0", port=5000)
