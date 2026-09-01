import pymupdf


pdf_path = "data/raw/Info_ar_25.pdf"

document = pymupdf.open(pdf_path)

page = document[2]

text = page.get_text()

print(text)