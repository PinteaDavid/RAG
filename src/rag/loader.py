import pymupdf

def load_pdf(path):
    pages = []
    doc = pymupdf.open(path)
    
    for i,page in enumerate(doc):
        text = page.get_text("text")
        text = clean_text(text)
        pages.append({"page": i + 1, "text": text})
    #print(pages[2])
    return pages

def clean_text(text):

    lines = []
    prefix = ""
    for line in text.splitlines():

        line = line.strip()

        if line == "•":
            prefix = "- "
            continue
        if line == "–":
            prefix = "  - "
            continue
        if not line:
            continue
        lines.append(prefix + line)
        prefix = ""
    return "\n".join(lines)