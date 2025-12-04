import os
import PyPDF2
import re
from collections import Counter
def extract_text_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text
def extract_info(text):
    phone = re.findall(r'\+?\d{10,12}', text)
    return phone
def score_relevance(text, keywords):
    words = text.lower().split()
    matches = Counter(words)
    score = sum(matches[k.lower()] for k in keywords)
    return score
folder_path = "Path of the resume"
keywords = ['Python', 'data', 'analysis']
for file_name in os.listdir(folder_path):
    if file_name.lower().endswith(".pdf"):
        pdf_path = os.path.join(folder_path, file_name)
        print(f"==============================")
        print(f"Processing: {file_name}")
        print(f"==============================")
        text = extract_text_from_pdf(pdf_path)
        phone = extract_info(text)
        score = score_relevance(text, keywords)
        print(f"Extracted Text: {text[:100]}...")
        print(f"Phone: {phone}")
        print(f"Relevance Score: {score}")