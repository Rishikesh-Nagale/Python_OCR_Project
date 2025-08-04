# OCR and PDF Data Extraction Project

This project extracts structured data from a scanned PDF file that contains text and images.

## Features

- Extracts images from PDF pages
- Performs OCR (Optical Character Recognition) on the extracted images using Tesseract
- Extracts meaningful data from the OCR text using regex patterns
- Saves the extracted data into a structured JSON file

## Technologies Used

- Python
- PyMuPDF (`fitz`) for PDF handling
- Pillow for image processing
- pytesseract for OCR
- re (Regex) for pattern extraction

## Output

- `output_images/`: Folder containing extracted images from PDF
- `ocr_output.txt`: Extracted text from OCR
- `regex_output.json`: Final structured data (emails, dates, prices, etc.)

## How to Run

1. Install requirements:
   ```bash
   pip install pymupdf pillow pytesseract

2. Ensure Tesseract OCR is installed and the path is set correctly in `pdf_utils.py`.

3. Run the main script:
   ```bash
   python main.py
   ```
- The script will process the PDF, extract images, perform OCR, and save the structured data.

---

This project is a simple pipeline for converting unstructured PDFs into usable data using OCR and regex.