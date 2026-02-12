"""
Main program for the pdf-questions-generator app
"""

from pypdf import PdfReader

reader = PdfReader("sources/example_SNPC.pdf")
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"
    print(text)

print(text)

with open("outputs/text-to-analyze.txt", "w", encoding='utf-8') as f:
    f.write(text)
