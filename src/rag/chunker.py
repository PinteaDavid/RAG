MIN_CHARS = 100

def make_chunks(pages):

    chunks = []
    section = ""
    for page in pages:

        if len(page["text"]) < MIN_CHARS:
            if page["text"]:
                section = page["text"].replace("\n", " - ")
            continue
        chunks.append({
            "id":len(chunks),
            "page": page["page"],
            "section": section,
            "text": page["text"]
        })
    return chunks