import pdfplumber

def parse_pdf(file_path):
    text = ""

    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + " "
    except Exception as e:
        print("Error:", e)

    return text.strip()

# --- NEW FEATURE START ---
def extract_text_from_pdf(file_path):
    return parse_pdf(file_path)
# --- NEW FEATURE END ---