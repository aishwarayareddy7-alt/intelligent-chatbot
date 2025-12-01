import io
from pypdf import PdfReader

def extract_text_from_pdf(file_stream):
    """
    Extracts text from a PDF file stream.
    
    Args:
        file_stream: A file-like object containing the PDF data.
        
    Returns:
        str: The extracted text from the PDF.
    """
    try:
        reader = PdfReader(file_stream)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error extracting text: {str(e)}"
