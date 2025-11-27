import subprocess
import sys
import os

# Paths to files
requirements_file = "requirements.txt"
pdf_to_xml_script = "pdf_to_xml.py"
xml_to_csv_script = "Xml to CSV.py"

# Step 1: Install dependencies from requirements.txt
if os.path.exists(requirements_file):
    print("Installing dependencies from requirements.txt...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_file])
else:
    print("⚠ requirements.txt not found. Skipping dependency installation.")

# Step 2: Run pdf_to_xml.py
if os.path.exists(pdf_to_xml_script):
    print("Running pdf_to_xml.py...")
    subprocess.check_call([sys.executable, pdf_to_xml_script])
else:
    print("⚠ pdf_to_xml.py not found.")

# Step 3: Run Xml to CSV.py
if os.path.exists(xml_to_csv_script):
    print("Running Xml to CSV.py...")
    subprocess.check_call([sys.executable, xml_to_csv_script])
else:
    print("⚠ Xml to CSV.py not found.")