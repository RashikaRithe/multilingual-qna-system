from extractors.pdf_reader import read_pdf
from preprocessing.cleaner import clean_text
from preprocessing.chunker import chunk_text

from qna.generator import generate_questions

from translation.translator import translate_text

from excel.excel_writer import save_excel


text = read_pdf("input_files/IKS.pdf")

text = clean_text(text)

chunks = chunk_text(text)

english = []
hindi = []
marathi = []

for chunk in chunks:

    question = generate_questions(chunk)

    answer = chunk[:300]

    english.append([
        question,
        answer
    ])

    hindi.append([
        translate_text(question, "hi"),
        translate_text(answer, "hi")
    ])

    marathi.append([
        translate_text(question, "mr"),
        translate_text(answer, "mr")
    ])

save_excel(
    english,
    hindi,
    marathi,
    "output/QnA.xlsx"
)

print("Project Completed Successfully!")