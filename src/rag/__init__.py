from rag.loader import load_pdf
from rag.chunker import make_chunks
from rag.embedder import embed_chunks
from rag.search import search

def main():
    pdf_path = "?.pdf"
    pages = load_pdf(pdf_path)
    chunks = make_chunks(pages)

    vectors = embed_chunks(chunks)
    print(vectors.shape)

    while True:
        query = input("\nIntrebare:")
        if not query:
            break
        for r in search(query, chunks, vectors):
            c = r["chunk"]
            title = c["text"].splitlines()[0]
            print(f"  {r['score']:.3f}  p.{c['page']:<4} {title}")

    