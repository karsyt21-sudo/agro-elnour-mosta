from pypdf import PdfReader
import os

pdfs = [
    r'C:\Users\karsy\Downloads\produits agro el nour mosta\انفيرون 6%.pdf',
    r'C:\Users\karsy\Downloads\produits agro el nour mosta\نشرة انفاسيت_1.pdf',
    r'C:\Users\karsy\Downloads\produits agro el nour mosta\نشرة انفازيم.pdf',
    r'C:\Users\karsy\Downloads\produits agro el nour mosta\نشرة انفيرت.pdf',
    r'C:\Users\karsy\Downloads\produits agro el nour mosta\نشرة تيتان.pdf',
]

for pdf_path in pdfs:
    reader = PdfReader(pdf_path)
    name = os.path.basename(pdf_path)
    print(f'\n=== {name} ({len(reader.pages)} pages) ===')
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            print(f'--- Page {i+1} ---')
            print(text[:3000])
        else:
            print(f'--- Page {i+1} --- [NO TEXT EXTRACTED]')
