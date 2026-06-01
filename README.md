# Chatbot

A simple command-line chatbot powered by Llama 3.3 70B via the Groq API.

## Setup

**1. Clone and install**
```bash
git clone https://github.com/DTS-11/chatbot-retrieval.git
cd chatbot-retrieval
pip install -r requirements.txt
```

**2. Get a free Groq API key**

Sign up at [console.groq.com](https://console.groq.com) → API Keys → Create Key

**3. Configure**
```bash
cp .env.example .env
# Add your key:
# GROQ_API_KEY=gsk_...
```

**4. Run**
```bash
python main.py
```
