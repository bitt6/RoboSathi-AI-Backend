import os
import requests
from flask import Flask, jsonify, request

app = Flask(__name__)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"

@app.get("/")
def home():
    return jsonify({"service": "RoboSathi AI Backend", "status": "running", "health": "/health", "chat": "POST /chat"})

@app.get("/health")
def health():
    return jsonify({"ok": True, "service": "RoboSathi AI Backend"})

@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message")
    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Please provide a non-empty 'message'."}), 400
    if not GEMINI_API_KEY:
        return jsonify({"error": "Gemini API key is not configured on the server."}), 503
    try:
        response = requests.post(
            GEMINI_URL,
            params={"key": GEMINI_API_KEY},
            json={"contents": [{"role": "user", "parts": [{"text": message.strip()}]}]},
            timeout=45
        )
        response.raise_for_status()
        result = response.json()
        candidates = result.get("candidates", [])
        if not candidates:
            return jsonify({"error": "Gemini returned no response."}), 502
        parts = candidates[0].get("content", {}).get("parts", [])
        answer = "\n".join(p.get("text", "") for p in parts if p.get("text")).strip()
        if not answer:
            return jsonify({"error": "Gemini returned an empty answer."}), 502
        return jsonify({"reply": answer})
    except requests.HTTPError:
        try:
            details = response.json()
        except ValueError:
            details = {"message": response.text[:1000]}
        return jsonify({"error": "Gemini API request failed.", "details": details}), 502
    except requests.RequestException as exc:
        return jsonify({"error": "Could not connect to Gemini API.", "details": str(exc)}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
