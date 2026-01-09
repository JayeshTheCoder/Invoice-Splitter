import os
from PIL import Image
import pytesseract
from pdf2image import convert_from_path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pypdf import PdfReader, PdfWriter # Use pypdf for modern PDF handling
import json


def extract_header_text(pdf_path, poppler_path, tesseract_cmd):
    """
    Converts a PDF to images and extracts text only from the header.
    """
    header_texts = []
    print("Converting PDF to images and cropping headers...")

    try:
        images = convert_from_path(pdf_path, 300, poppler_path=poppler_path)
    except Exception as e:
        print(f"Error: PDF to image conversion failed. Please check your Poppler path.")
        print(f"Details: {e}")
        return []

    for i, page_image in enumerate(images):
        width, height = page_image.size
        # Using your tweaked crop box of 12.5%
        crop_box = (0, 0, width, int(height * 0.125))
        header_image = page_image.crop(crop_box)
        pytesseract.pytesseract.tesseract_cmd = tesseract_cmd
        text = pytesseract.image_to_string(header_image)
        header_texts.append(text)
        print(f"  - Extracted header text from page {i + 1}")
        print(header_texts)
    return header_texts


def group_pages_by_similarity(pages_text, lower_threshold, upper_threshold):
    """
    Groups pages based on the custom rule: club if outside the threshold range,
    break if inside.
    """
    if not pages_text or len(pages_text) < 2:
        return [[i + 1] for i in range(len(pages_text))]

    vectorizer = TfidfVectorizer().fit_transform(pages_text)
    similarity_matrix = cosine_similarity(vectorizer)
    print("\nCosine Similarity Matrix (based on headers):")
    similarity_json = json.dumps(similarity_matrix.tolist(), indent=2)
    print(similarity_json)  # Print as JSON

    # Save similarity matrix to a JSON file
    with open("similarity_matrix.json", "w") as f:
        f.write(similarity_json)

    groups = []
    visited_pages = set()
    for i in range(len(pages_text)):
        if i not in visited_pages:
            current_group = {i}
            for j in range(i + 1, len(pages_text)):
                score = similarity_matrix[i, j]
                
                # --- THIS IS THE MODIFIED LOGIC ---
                # Club pages if score is > 0.92 OR < 0.8
                if score > upper_threshold or score < lower_threshold:
                    current_group.add(j)
                else:
                    break
            visited_pages.update(current_group)
            groups.append(sorted([p + 1 for p in current_group]))
            
    return groups


def save_split_pdfs(original_pdf_path, page_groups, output_dir="split_invoices/scanned-test/tforce4"):
    """
    Saves the grouped pages into separate PDF files.
    """
    print(f"\nSaving split PDFs to '{output_dir}' directory...")
    os.makedirs(output_dir, exist_ok=True)
    input_pdf = PdfReader(original_pdf_path)

    for i, group in enumerate(page_groups):
        pdf_writer = PdfWriter()
        for page_num in group:
            page_index = page_num - 1
            pdf_writer.add_page(input_pdf.pages[page_index])
            
        output_filename = os.path.join(output_dir, f"Invoice_Group_{i + 1}_Pages_{group}.pdf")
        with open(output_filename, "wb") as out_file:
            pdf_writer.write(out_file)
        print(f"  - Successfully created {output_filename}")


# --- Main Execution ---
if __name__ == "__main__":
    # IMPORTANT: Update these paths to match your system
    PDF_FILE_PATH = r"TForce4.pdf"
    POPPLER_EXE_PATH = r"C:\\Users\\singh-128\\AppData\\Local\\Programs\\Python\\Python312\\Lib\\site-packages\\pdf2image\\poppler-24.07.0\\Library\\bin"
    TESSERACT_EXE_PATH = r'C:\\Users\\singh-128\\AppData\\Local\\Programs\\Tesseract-OCR\\tesseract.exe'

    # 1. Extract text only from the header of each page
    header_texts = extract_header_text(PDF_FILE_PATH, POPPLER_EXE_PATH, TESSERACT_EXE_PATH)

    if header_texts:
        # 2. Define the thresholds for your custom logic
        LOWER_BREAK_THRESHOLD = 0.79
        UPPER_BREAK_THRESHOLD = 0.92
        
        page_groups = group_pages_by_similarity(
            header_texts,
            lower_threshold=LOWER_BREAK_THRESHOLD,
            upper_threshold=UPPER_BREAK_THRESHOLD
        )

        print(f"\n--- Document Split Results (Break Range: {LOWER_BREAK_THRESHOLD}-{UPPER_BREAK_THRESHOLD}) ---")
        for i, group in enumerate(page_groups):
            print(f"Invoice Group {i + 1}: Pages {group}")

        # 3. Save the grouped pages into separate PDF files
        save_split_pdfs(PDF_FILE_PATH, page_groups)