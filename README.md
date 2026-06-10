# 🤖 AI Chatbot — Flask + Groq LLM API

A conversational AI chatbot built with Python and Flask, powered by the **free Groq API** (LLaMA 3 model). Features multi-turn conversation memory and a clean dark-themed UI.

## 🚀 Features
- Multi-turn conversation with memory (last 6 messages)
- Powered by LLaMA 3 (8B) via Groq's free API
- Clean responsive dark UI
- Clear chat functionality
- REST API endpoint (`/chat`)

## 🛠️ Tech Stack
- **Backend:** Python, Flask
- **AI Model:** LLaMA 3 via Groq API (free tier)
- **Frontend:** HTML, CSS, Vanilla JS

## ⚙️ Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/ai-chatbot.git
cd ai-chatbot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Get your FREE Groq API key at https://console.groq.com

# 4. Set your API key
export GROQ_API_KEY="your_key_here"   # Linux/Mac
set GROQ_API_KEY=your_key_here        # Windows

# 5. Run
python app.py
```

Open `http://localhost:5000` in your browser.

## 📁 Project Structure
```
ai-chatbot/
├── app.py              # Flask backend + Groq API integration
├── requirements.txt
├── templates/
│   └── index.html      # Chat UI
└── README.md
```

## 👤 Author
**Pothulapally Charan** — AI/ML Engineer  
[LinkedIn](https://linkedin.com/in/charan-8b3362352)
