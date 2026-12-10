
from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


if __name__ == "__main__":
    text = load_pdf("data/gita.pdf")
    print(text[:300])

  