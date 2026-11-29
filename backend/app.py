from pathlib import Path
import json
from flask import Flask, jsonify, request, send_from_directory

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"
DATA = ROOT / "data"

app = Flask(__name__, static_folder=str(FRONTEND), static_url_path="")
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

def read_json(filename):
    path = DATA / filename
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/")
def home():
    return send_from_directory(FRONTEND, "index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "project": "DawaiCheck", "mode": "prototype"})

@app.get("/api/resources")
def resources():
    return jsonify(read_json("resources.json"))

@app.get("/api/facilities")
def facilities():
    return jsonify(read_json("facilities.json"))

@app.get("/api/demo-records")
def demo_records():
    return jsonify(read_json("demo_records.json"))

@app.post("/api/document-check")
def document_check():
    # Privacy-first demo: inspect metadata only; never save or interpret the file.
    uploaded = request.files.get("document")
    if uploaded is None or not uploaded.filename:
        return jsonify({"error": "No document was selected."}), 400
    return jsonify({
        "filename": uploaded.filename,
        "message": "Demo received file metadata only. The file was not stored, OCR-processed, or medically interpreted.",
        "medical_advice": False
    })

@app.errorhandler(413)
def too_large(_error):
    return jsonify({"error": "File exceeds the 5 MB demo limit."}), 413

if __name__ == "__main__":
    print("DawaiCheck running at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)
