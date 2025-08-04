from PIL import Image
import pytesseract
import pymupdf
import os
import re
import json

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_images_from_pdf(pdf_path: str, output_folder: str = "extracted_images") -> list:
    """
    Extracts images from each page of a PDF and saves them as PNG files.

    Args:
        pdf_path (str): Path to the PDF file.
        output_folder (str): Folder to save extracted images.

    Returns:
        List of file paths to saved images.
    """
    doc = pymupdf.open(pdf_path)
    saved_images = []

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for page_index in range(len(doc)):
        page = doc[page_index]
        image_list = page.get_images(full=True)

        if image_list:
            print(f"Found {len(image_list)} images on page {page_index}")
        else:
            print(f"No images found on page {page_index}")

        for image_index, img in enumerate(image_list, start=1):
            xref = img[0]
            pix = pymupdf.Pixmap(doc, xref)

            if pix.n - pix.alpha > 3:  # If CMYK, convert to RGB
                pix = pymupdf.Pixmap(pymupdf.csRGB, pix)

            image_filename = os.path.join(output_folder, f"page_{page_index}-image_{image_index}.png")
            pix.save(image_filename)
            saved_images.append(image_filename)
            pix = None

    return saved_images

def extract_text_from_image(image_path: str) -> str:
    """Extract text from a given image using pytesseract."""
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        print(f"Error processing image {image_path}: {e}")
        return ""
    
def regex_from_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        text = file.read()

    # Normalize line endings
    text = text.replace('\r\n', '\n')

    results = {
        "emails": re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text),
        "dates": re.findall(r"\b(?:\d{4}[-/]\d{2}[-/]\d{2})\b", text),
        "invoice_numbers": re.findall(r"(?:Invoice\s*#?\d+)", text, re.IGNORECASE),
        "prices": re.findall(r"\$\d+\.\d{2}", text),
        "item_lines": re.findall(r"Item\s+\w+\s+\d+x\s+\$\d+\.\d{2}", text)
    }

    with open("regex_output.json", "w", encoding="utf-8") as json_file:
        json.dump(results, json_file, indent=4)

    print("Regex results saved to regex_output.json")