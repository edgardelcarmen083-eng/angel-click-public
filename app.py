
import os
from flask import Flask, jsonify, request, send_file

app = Flask(__name__)

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/health")
def health():
    return jsonify({"status": "ANGEL CLICK PUBLIC funcionando"})

@app.route("/api/jobs", methods=["POST"])
def create_job():
    data = request.get_json(silent=True) or {}

    video_url = data.get("url", "").strip()
    clips = data.get("clips", 1)

    if not video_url.startswith(("https://www.youtube.com/", "https://youtu.be/")):
        return jsonify({"error": "Enlace de YouTube no válido"}), 400

    try:
        clips = int(clips)
    except (ValueError, TypeError):
        return jsonify({"error": "Cantidad de clips no válida"}), 400

    if clips < 1 or clips > 5:
        return jsonify({"error": "Puedes solicitar entre 1 y 5 clips"}), 400

    return jsonify({
        "message": "Solicitud recibida. El motor de creación de clips todavía no está conectado.",
        "clips_requested": clips
    }), 501

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
  
