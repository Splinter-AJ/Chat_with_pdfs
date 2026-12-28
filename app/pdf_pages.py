import pymupdf

doc = pymupdf.open(r"data\Lessons and Exercises.pdf")

text = ""
for page in doc:
    text += page.get_text()

print(len(text))