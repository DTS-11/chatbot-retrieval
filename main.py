import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

from retrieval import Retriever

load_dotenv()

retriever = Retriever()
for f in Path("data").glob("*.txt"):
    retriever.add(f.read_text(encoding="utf-8"), f.name)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
history = []

print("Chatbot  |  type 'quit' to exit\n")

while True:
    user_input = input("You: ").strip()
    if not user_input or user_input.lower() in ("quit", "exit"):
        break

    chunks = retriever.search(user_input)
    if chunks:
        context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)
        content = f"Context:\n{context}\n\nQuestion: {user_input}"
    else:
        content = user_input

    history.append({"role": "user", "content": content})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history,
    )

    reply = response.choices[0].message.content
    print(f"\nAssistant: {reply}\n")

    history[-1]["content"] = user_input
    history.append({"role": "assistant", "content": reply})
