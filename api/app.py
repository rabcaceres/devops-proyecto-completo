from flask import Flask, jsonify
import os
import json

app = Flask(__name__)

DATA_FILE = os.getenv("DATA_PATH", "/app/data/documentos.json")

def load_documents():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return [
        {"id": 1, "titulo": "Manual de Procedimientos Administrativos 2026", "categoria": "Normativa", "estado": "Vigente"},
        {"id": 2, "titulo": "Protocolo de Gestión de Solicitudes Internas", "categoria": "Operaciones", "estado": "Vigente"},
        {"id": 3, "titulo": "Guía de Seguridad y DevSecOps", "categoria": "Tecnología", "estado": "Vigente"}
    ]

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "api-documentos"}), 200

@app.route('/api/documentos', methods=['GET'])
def get_documents():
    docs = load_documents()
    return jsonify({"status": "success", "total": len(docs), "documentos": docs}), 200

if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
