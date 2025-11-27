import os
import xml.etree.ElementTree as ET
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font

# Input and output directories
input_dir = "output"
output_dir = "output_csv"
os.makedirs(output_dir, exist_ok=True)

# Function to extract fields from XML
def extract_fields(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    textboxes = []
    for textbox in root.findall(".//textbox"):
        text_element = textbox.find("text")
        if text_element is not None:
            text = text_element.text.strip()
            bbox = textbox.attrib.get("bbox", "")
            try:
                x_coord = float(bbox.split(",")[0])
                y_coord = float(bbox.split(",")[1])
            except:
                x_coord, y_coord = 0.0, 0.0
            textboxes.append((text, x_coord, y_coord))

    # Extract Account number and Invoice number
    account_number = None
    invoice_number = None
    for text, _, _ in textboxes:
        if "account number" in text.lower():
            lines = text.split("\n")
            if len(lines) > 1:
                account_number = lines[1].strip()
        if "invoice number" in text.lower():
            lines = text.split("\n")
            if len(lines) > 1:
                invoice_number = lines[1].strip()

    # Extract Taxes and Total current charges
    taxes = None
    total_current = None

    for label in ["Taxes", "Total current charges"]:
        label_boxes = [(x, y) for t, x, y in textboxes if t.lower() == label.lower()]
        if label_boxes:
            lx, ly = label_boxes[0]
            candidates = [(t, x, y) for t, x, y in textboxes if any(c.isdigit() for c in t) and abs(y - ly) <= 3 and x > lx]
            if candidates:
                closest = min(candidates, key=lambda c: abs(c[1] - lx))
                value = closest[0].replace("$", "").replace(",", "").strip()
                if label == "Taxes":
                    taxes = value
                elif label == "Total current charges":
                    total_current = value

    # Calculate Pretax = Total current charges - Taxes
    pretax = None
    try:
        if total_current and taxes:
            pretax = str(round(float(total_current) - float(taxes), 2))
    except:
        pretax = None

    return account_number, invoice_number, taxes, total_current, pretax

# Create Excel workbook
wb = Workbook()
ws = wb.active
ws.title = "Invoice Data"

# Header row
headers = ["Account number", "Invoice number", "Taxes", "Total current charges", "Pretax"]
ws.append(headers)

# Apply header formatting (bold)
for col in range(1, len(headers) + 1):
    cell = ws.cell(row=1, column=col)
    cell.font = Font(bold=True)

# Yellow fill for first column
yellow_fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")

# Process XML files and write rows
for filename in os.listdir(input_dir):
    if filename.lower().endswith(".xml"):
        file_path = os.path.join(input_dir, filename)
        fields = extract_fields(file_path)
        ws.append(fields)

# Apply yellow fill to first column (Account number)
for row in range(2, ws.max_row + 1):
    ws.cell(row=row, column=1).fill = yellow_fill

# Auto-adjust column widths
for col in ws.columns:
    max_length = 0
    col_letter = col[0].column_letter
    for cell in col:
        if cell.value:
            max_length = max(max_length, len(str(cell.value)))
    ws.column_dimensions[col_letter].width = max_length + 2

# Save Excel file
excel_path = os.path.join(output_dir, "account_invoice_charges.xlsx")
wb.save(excel_path)

print(f"✅ Extracted fields and saved to '{excel_path}' with formatting applied.")