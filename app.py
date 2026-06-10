from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")  # Free at console.groq.com

chat_history = []

def ask_groq(user_message, history):
    """Call Groq free API (llama3-8b-8192)"""
    messages = [{"role": "system", "content": "You are a helpful AI assistant."}]
    for h in history[-6:]:  # last 6 turns for context
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": user_message})

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "llama3-8b-8192",
        "messages": messages,
        "max_tokens": 512
    }
    res = requests.post("https://api.groq.com/openai/v1/chat/completions",
                        headers=headers, json=payload, timeout=30)
    res.raise_for_status()
    return res.json()["choices"][0]["message"]["content"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_msg = data.get("message", "").strip()
    if not user_msg:
        return jsonify({"error": "Empty message"}), 400

    try:
        reply = ask_groq(user_msg, chat_history)
        chat_history.append({"role": "user",      "content": user_msg})
        chat_history.append({"role": "assistant",  "content": reply})
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/clear", methods=["POST"])
def clear():
    chat_history.clear()
    return jsonify({"status": "cleared"})

if __name__ == "__main__":
    app.run(debug=True)
