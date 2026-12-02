from rag.loader import load_pdf
from rag.chunker import make_chunks
from rag.embedder import embed_chunks
from rag.search import search
from rag.llm import answer

def main():
    pdf_path = "CursAR.pdf"
    pages = load_pdf(pdf_path)
    chunks = make_chunks(pages)

    vectors = embed_chunks(chunks)
    print(vectors.shape)

    while True:
        query = input("\nIntrebare:")
        if not query:
            break
        res = search(query, chunks, vectors)
        for r in res:
            c = r["chunk"]
            title = c["text"].splitlines()[0]
            print(f"  {r['score']:.3f}  p.{c['page']:<4} {title}")

        print("\n" + answer(query,res))

    