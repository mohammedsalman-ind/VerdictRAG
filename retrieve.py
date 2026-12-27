import sys
import faiss
from sentence_transformers import SentenceTransformer
from ingest import extract_pages, chunk_pages

model = SentenceTransformer("all-MiniLM-L6-v2")

def build_index(chunks):
    texts = [c["text"] for c in chunks]
    vectors = model.encode(texts, normalize_embeddings=True)
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return index

def search(claim, chunks, index, k=3):
    query = model.encode([claim], normalize_embeddings=True)
    scores, ids = index.search(query, min(k, len(chunks)))
    return [{**chunks[i], "score": float(s)} for s, i in zip(scores[0], ids[0])]

if __name__ == "__main__":
    chunks = chunk_pages(extract_pages(sys.argv[1]))
    index = build_index(chunks)
    for r in search(sys.argv[2], chunks, index):
        print(f"\nPage {r['page']}  score={r['score']:.2f}")
        print(r["text"][:200])