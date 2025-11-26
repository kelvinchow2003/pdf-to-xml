import os

import xml.etree.ElementTree as ET

from xml.dom import minidom

from pdfminer.high_level import extract_pages

from pdfminer.layout import LTTextContainer

# Configuration

INPUT_FOLDER = 'input'

OUTPUT_FOLDER = 'output'

def create_xml_element(parent, tag, attributes=None, text=None):

    """Helper to create an XML element with attributes and text."""

    element = ET.SubElement(parent, tag, attributes or {})

    if text:

        element.text = text

    return element

def convert_single_pdf(pdf_path, xml_path):

    """

    Converts a single PDF file to XML.

    Returns True if successful, False otherwise.

    """

    try:

        root = ET.Element("document", source=pdf_path)

        # Extract pages and text

        for page_layout in extract_pages(pdf_path):

            page_elem = create_xml_element(root, "page", {

                "id": str(page_layout.pageid),

                "width": f"{page_layout.width:.2f}", 

                "height": f"{page_layout.height:.2f}"

            })

            for element in page_layout:

                if isinstance(element, LTTextContainer):

                    bbox = ",".join([f"{coord:.2f}" for coord in element.bbox])

                    textbox_elem = create_xml_element(page_elem, "textbox", {"bbox": bbox})

                    text_content = element.get_text().strip()

                    if text_content: # Only add if there is text

                        create_xml_element(textbox_elem, "text", text=text_content)

        # Pretty print and save

        xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="    ")

        with open(xml_path, "w", encoding="utf-8") as f:

            f.write(xml_str)

        return True

    except Exception as e:

        print(f"   [!] Error converting {pdf_path}: {str(e)}")

        return False

def main():

    # 1. Check if input folder exists

    if not os.path.exists(INPUT_FOLDER):

        print(f"Error: The folder '{INPUT_FOLDER}' does not exist.")

        print("Please create a folder named 'input' and put your PDF files in it.")

        return

    # 2. Create output folder if it doesn't exist

    if not os.path.exists(OUTPUT_FOLDER):

        os.makedirs(OUTPUT_FOLDER)

        print(f"Created output folder: '{OUTPUT_FOLDER}'")

    # 3. Get list of PDF files

    files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith('.pdf')]

    total_files = len(files)

    if total_files == 0:

        print(f"No PDF files found in '{INPUT_FOLDER}'.")

        return

    print(f"Found {total_files} PDF files. Starting conversion...\n")

    # 4. Process files

    successful_count = 0

    for i, filename in enumerate(files, 1):

        input_path = os.path.join(INPUT_FOLDER, filename)

        # Create output filename (replace .pdf with .xml)

        output_filename = os.path.splitext(filename)[0] + ".xml"

        output_path = os.path.join(OUTPUT_FOLDER, output_filename)

        print(f"[{i}/{total_files}] Converting '{filename}'...")

        if convert_single_pdf(input_path, output_path):

            successful_count += 1

    # 5. Summary

    print("-" * 30)

    print(f"Processing complete.")

    print(f"Successfully converted: {successful_count}/{total_files}")

    print(f"XML files saved to: {os.path.abspath(OUTPUT_FOLDER)}")

if __name__ == "__main__":

    main()
 