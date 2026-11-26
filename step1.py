import pymupdf

doc = pymupdf.open("CursAR.pdf")

print("Number of pages:", doc.page_count)

page = doc[0]
print(page.get_text("text"))

