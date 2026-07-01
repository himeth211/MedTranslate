"""
OCR Engine module for text extraction from images and PDF files.
"""

import io
import os
from PIL import Image
import pytesseract
import pypdf

# Configures the Tesseract path on Windows if it is not in the system's PATH
# default_windows_tesseract = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
default_windows_tesseract = r"C:\Users\User\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
if os.path.exists(default_windows_tesseract):
    pytesseract.pytesseract.tesseract_cmd = default_windows_tesseract


def extract_text_from_image(image_bytes: io.BytesIO) -> str:
    """
    Extracts text from image bytes using pytesseract.
    
    Raises:
        RuntimeError: If Tesseract OCR is not installed or configured on the host machine.
    """
    try:
        image = Image.open(image_bytes)
        text = pytesseract.image_to_string(image)
        return text
    except pytesseract.TesseractNotFoundError as e:
        raise RuntimeError(
            "Tesseract OCR engine was not found on your system. "
            "Please ensure Tesseract is installed and the binary path is added to your environment variables, "
            "or enter the prescription text manually."
        ) from e
    except Exception as e:
        raise RuntimeError(
            f"An error occurred while performing OCR on the image: {str(e)}"
        ) from e

def extract_text_from_pdf(pdf_bytes: io.BytesIO) -> str:
    """
    Extracts text from PDF bytes using pypdf.
    
    For digital PDFs, extracts text directly.
    For scanned PDFs, it raises a helpful notice or attempts page text extraction.
    """
    try:
        reader = pypdf.PdfReader(pdf_bytes)
        text_pages = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                text_pages.append(text)
                
        extracted = "\n".join(text_pages).strip()
        
        if not extracted:
            raise ValueError(
                "No text could be extracted from the PDF. It may be a scanned image-only PDF. "
                "Please upload the prescription as an image (.png, .jpg) or enter the text manually."
            )
            
        return extracted
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise RuntimeError(
            f"An error occurred while parsing the PDF: {str(e)}"
        ) from e

