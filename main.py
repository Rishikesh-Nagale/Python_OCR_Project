print("Running main.py...")

from pdf_utils import extract_images_from_pdf, extract_text_from_image, regex_from_file
import os

pdf_path = "receipt_output.pdf"
output_dir = "output_images"

# Step 1: Extract images from PDF
saved_images = extract_images_from_pdf(pdf_path, output_dir)

# Step 2: Extract text from each image
ocr_texts = []
for img_path in saved_images:
    text = extract_text_from_image(img_path)
    ocr_texts.append((img_path, text))

# Step 3: Save OCR text to file
with open("ocr_output.txt", "w", encoding="utf-8") as f:
    for img_path, text in ocr_texts:
        f.write(f"--- {img_path} ---\n{text}\n\n")

# Step 4: Run basic regex on the OCR output
regex_from_file("ocr_output.txt")

print("Main script execution completed.")