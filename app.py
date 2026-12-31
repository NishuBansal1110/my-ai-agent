from pathlib import Path
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from fpdf import FPDF
import requests

app = Flask(__name__)
CORS(app)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5-coder:7b"

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

chat_history = [
    {"role": "system", "content": "Tum ek smart coding aur ML/AI study assistant ho."}
]

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "")
    chat_history.append({"role": "user", "content": user_msg})

    payload = {
        "model": MODEL,
        "messages": chat_history,
        "stream": False
    }
    res = requests.post(OLLAMA_URL, json=payload).json()
    reply = res["message"]["content"]

    chat_history.append({"role": "assistant", "content": reply})
    return jsonify({"reply": reply})

@app.route("/save-file", methods=["POST"])
def save_file():
    data = request.json or {}
    filename = Path(data.get("filename", "output.md")).name
    content = data.get("content", "")

    if not filename or not content:
        return jsonify({"error": "filename aur content dono chahiye"}), 400

    target = (OUTPUT_DIR / filename).resolve()
    if OUTPUT_DIR not in target.parents:
        return jsonify({"error": "Invalid path"}), 400

    target.write_text(content, encoding="utf-8")
    return jsonify({"status": "saved", "path": str(target)})

@app.route("/export-pdf", methods=["POST"])
def export_pdf():
    data = request.json or {}
    filename = Path(data.get("filename", "notes.pdf")).name
    if not filename.lower().endswith(".pdf"):
        filename += ".pdf"

    content = data.get("content", "")
    if not content:
        return jsonify({"error": "content chahiye"}), 400

    target = (OUTPUT_DIR / filename).resolve()
    if OUTPUT_DIR not in target.parents:
        return jsonify({"error": "Invalid path"}), 400

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Helvetica", size=11)

    safe_text = content.encode("latin-1", errors="replace").decode("latin-1")
    pdf.multi_cell(0, 6, safe_text)
    pdf.output(str(target))

    return send_file(target, as_attachment=True)

@app.route("/reset", methods=["POST"])
def reset():
    chat_history.clear()
    chat_history.append({"role": "system", "content": "Tum ek smart coding aur ML/AI study assistant ho."})
    return jsonify({"status": "cleared"})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
