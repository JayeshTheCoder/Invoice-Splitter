import os
from PIL import Image
import pytesseract
from pdf2image import convert_from_path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pypdf import PdfReader, PdfWriter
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
        return None

    for i, page_image in enumerate(images):
        width, height = page_image.size
        crop_box = (0, 0, width, int(height * 0.125))
        header_image = page_image.crop(crop_box)
        pytesseract.pytesseract.tesseract_cmd = tesseract_cmd
        text = pytesseract.image_to_string(header_image)
        header_texts.append(text)
        
    print(f"  - Extracted header text from all pages.")
    return header_texts

def group_pages_by_similarity(pages_text, lower_threshold, upper_threshold, similarity_matrix, start_index=0):
    """
    Groups pages based on a custom rule, starting from a given index.
    """
    similarity_json = json.dumps(similarity_matrix.tolist(), indent=2)
    print(similarity_json)  # Print as JSON

    # Save similarity matrix to a JSON file
    with open("similarity_matrix.json", "w") as f:
        f.write(similarity_json)

    groups = []
    visited_pages = set()
    
    for i in range(start_index, len(pages_text)):
        if i not in visited_pages:
            current_group = {i}
            for j in range(i + 1, len(pages_text)):
                score = similarity_matrix[i, j]
                
                if score > upper_threshold or score < lower_threshold:
                    current_group.add(j)
                else:
                    break
            
            visited_pages.update(current_group)
            groups.append(sorted([p + 1 for p in current_group]))
            
    return groups

def merge_blank_pages_into_previous_group(page_groups, blank_page_indices):
    """
    Merges groups that only contain a blank page with the previous group.
    """
    if not page_groups:
        return []

    print("\nChecking for blank pages to merge...")
    merged_groups = []
    for group in page_groups:
        is_blank_group = len(group) == 1 and (group[0] - 1) in blank_page_indices
        
        if is_blank_group and merged_groups:
            print(f"  - Merging blank Page {group[0]} into the previous group.")
            merged_groups[-1].extend(group)
            merged_groups[-1].sort()
        else:
            merged_groups.append(group)
            
    return merged_groups

def save_split_pdfs(original_pdf_path, page_groups, output_dir="split_invoices/fastenal"):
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
            
        output_filename = os.path.join(output_dir, f"Invoice_Group_{i + 1}_Pages_{str(group)}.pdf")
        with open(output_filename, "wb") as out_file:
            pdf_writer.write(out_file)
        print(f"  - Successfully created {output_filename}")


# --- Main Execution ---
if __name__ == "__main__":
    PDF_FILE_PATH = r"fastenal.pdf"
    POPPLER_EXE_PATH = r"C:\\Users\\singh-128\\AppData\\Local\\Programs\\Python\\Python312\\Lib\\site-packages\\pdf2image\\poppler-24.07.0\\Library\\bin"
    TESSERACT_EXE_PATH = r'C:\\Users\\singh-128\\AppData\\Local\\Programs\\Tesseract-OCR\\tesseract.exe'

    header_texts = extract_header_text(PDF_FILE_PATH, POPPLER_EXE_PATH, TESSERACT_EXE_PATH)

    if header_texts:
        blank_page_indices = {i for i, text in enumerate(header_texts) if not text.strip()}
        if blank_page_indices:
            print(f"\nDetected blank headers on pages (1-based): {[p + 1 for p in sorted(list(blank_page_indices))]}")

        vectorizer = TfidfVectorizer().fit_transform(header_texts)
        similarity_matrix = cosine_similarity(vectorizer)

        LOWER_BREAK_THRESHOLD = 0.79
        UPPER_BREAK_THRESHOLD = 0.97
        
        final_page_groups = []
        successful_split = False
        
        for start_page_index in range(len(header_texts)):
            
            # --- THIS IS THE CORRECTED LOGIC ---
            # If the intended start page has a blank header, skip it and try the next one.
            if start_page_index in blank_page_indices:
                print(f"\nSkipping Page {start_page_index + 1} as a starting point because its header is blank.")
                continue

            print(f"\nAttempting split starting from Page {start_page_index + 1}...")
            
            initial_groups = [[p + 1] for p in range(start_page_index)]
            remaining_groups = group_pages_by_similarity(
                header_texts, 
                LOWER_BREAK_THRESHOLD, 
                UPPER_BREAK_THRESHOLD,
                similarity_matrix,
                start_index=start_page_index
            )
            
            current_total_groups = initial_groups + remaining_groups
            
            if len(current_total_groups) > 1:
                print(f"  - SUCCESS: Document split successfully.")
                final_page_groups = current_total_groups
                successful_split = True
                break
            else:
                print(f"  - Result: Single group found. Trying next start page...")

        if successful_split:
            final_page_groups = merge_blank_pages_into_previous_group(final_page_groups, blank_page_indices)
        else:
            final_page_groups = [list(range(1, len(header_texts) + 1))]

        print("\n--- Final Document Split Results ---")
        for i, group in enumerate(final_page_groups):
            print(f"Invoice Group {i + 1}: Pages {group}")
        
        save_split_pdfs(PDF_FILE_PATH, final_page_groups)