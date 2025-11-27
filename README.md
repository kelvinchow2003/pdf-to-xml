# PDF to XML and XML to Excel Converter

## Overview
This project automates the process of:
1. Converting PDF files into structured XML format.
2. Extracting key fields from the XML files and saving them into a formatted Excel file.

The workflow is managed by a `main.py` script that:
- Installs required dependencies from `requirements.txt`.
- Runs `pdf_to_xml.py` to convert PDFs to XML.
- Runs `Xml to CSV.py` to extract data and create an Excel file.

---

## Features
- Converts all PDFs in the `input` folder to XML files in the `output` folder.
- Extracts:
  - **Account number**
  - **Invoice number**
  - **Taxes**
  - **Total current charges**
  - **Pretax amount**
- Creates an Excel file with:
  - Bold headers
  - Yellow highlight for the **Account number** column
  - Auto-adjusted column widths

---

## Project Structure
```
project/
│
├── input/                # Place your PDF files here
├── output/               # XML files will be saved here
├── output_csv/           # Excel file will be saved here
├── pdf_to_xml.py         # Converts PDFs to XML
├── Xml to CSV.py         # Extracts data from XML and creates Excel
├── main.py               # Orchestrates the workflow
└── requirements.txt      # Python dependencies
```

---

## Installation
1. Clone or download the project.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage
1. Place your PDF files in the `input` folder.
2. Run the main script:
   ```bash
   python main.py
   ```
3. Check:
   - XML files in `output/`
   - Excel file (`account_invoice_charges.xlsx`) in `output_csv/`

---

## Requirements
- Python 3.8+
- Libraries:
  - `openpyxl` (for Excel formatting)
  - `pdfminer.six` (for PDF parsing)

---

## Notes
- If `input` folder does not exist, create it and add your PDFs.
- The Excel file will be formatted with headers in bold and the first column highlighted in yellow.
