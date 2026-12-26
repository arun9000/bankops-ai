from pathlib import Path
import pymupdf

# Find the main project folder
project_root = Path(__file__).resolve().parents[1]

# Choose where to save the sample PDF
output_dir = project_root / "data" / "raw"
output_dir.mkdir(parents=True, exist_ok=True)

pdf_path = output_dir / "sample_policy.pdf"

# Create a new PDF
document = pymupdf.open()

# Create page 1
page1 = document.new_page()

page1.insert_text(
    (72, 72),
    "BankOps AI - Address Change Policy",
    fontsize=18
)

page1.insert_textbox(
    pymupdf.Rect(72, 120, 520, 700),
    """
Customers requesting an address change must
submit valid proof of address.

The submitted document must be verified before
updating the customer's address.
""",
    fontsize=12
)

# Create page 2
page2 = document.new_page()

page2.insert_text(
    (72, 72),
    "Accepted Address Proofs",
    fontsize=18
)

page2.insert_textbox(
    pymupdf.Rect(72, 120, 520, 700),
    """
The following documents may be accepted as
proof of address, subject to verification:

- Electricity bills
- Water bills
- Bank statements

The operations employee must verify the
submitted document before processing.
""",
    fontsize=12
)

# Save the PDF
document.save(pdf_path)
document.close()

print(f"PDF created: {pdf_path}")