import docx2txt
from pdfminer.high_level import extract_text

def extract_text_from_resume(file):
    
    if file.name.endswith(".pdf"):
        text = extract_text(file)
        
    elif file.name.endswith(".docx"):
        text = docx2txt.process(file)
        
    else:
        text = ""
        
    return text