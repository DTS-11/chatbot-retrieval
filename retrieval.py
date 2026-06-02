import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class Retriever:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = faiss.IndexFlatIP(384)
        self.chunks = []

    def add(self, text, source):
        words = text.split()
        for i in range(0, len(words), 448):
            chunk = " ".join(words[i : i + 512])
            if len(chunk.strip()) > 50:
                self.chunks.append({"text": chunk, "source": source})

        if not self.chunks:
            return

        embeddings = self.model.encode(
            [c["text"] for c in self.chunks], convert_to_numpy=True
        ).astype(np.float32)
        faiss.normalize_L2(embeddings)
        self.index = faiss.IndexFlatIP(384)
        self.index.add(embeddings)

    def search(self, query, k=3):
        if self.index.ntotal == 0:
            return []
        emb = self.model.encode([query], convert_to_numpy=True).astype(np.float32)
        faiss.normalize_L2(emb)
        _, indices = self.index.search(emb, min(k, self.index.ntotal))
        return [self.chunks[i] for i in indices[0]]
