# Chatbot with Retrieval

A command-line RAG chatbot that retrieves relevant context from your documents before generating a response.

## Stack

- **LLM** — Llama 3.3 70B via [Groq](https://console.groq.com) (free)
- **Embeddings** — `all-MiniLM-L6-v2` via `sentence-transformers` (runs locally)
- **Vector search** — FAISS

## Setup

```bash
git clone https://github.com/DTS-11/chatbot-retrieval.git
cd chatbot-retrieval
pip install -r requirements.txt
```

Get a free API key at [console.groq.com](https://console.groq.com), then:

```bash
cp .env.example .env
# set GROQ_API_KEY=gsk_...
```

Add `.txt` files to the `data/` folder, then run:

```bash
python main.py
```

## Project structure

```
├── main.py        # chatbot loop with retrieval
├── retrieval.py   # chunking, embeddings, FAISS search
└── data/          # drop .txt documents here
```
