import os
import re

INPUT_FILE = "sample.txt"
OUTPUT_FILE = "extracted_emails.txt"

EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")


def extract_emails(input_file, output_file):
    if not os.path.isfile(input_file):
        print(f"Error: '{input_file}' not found.")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    print(f"Sample text from '{input_file}':")
    print(text, end="" if text.endswith("\n") else "\n")

    # Find all emails and remove duplicates while keeping order
    found_emails = EMAIL_PATTERN.findall(text)
    unique_emails = list(dict.fromkeys(found_emails))

    with open(output_file, "w", encoding="utf-8") as f:
        for email in unique_emails:
            f.write(email + "\n")

    print(f"Done! Extracted {len(unique_emails)} unique email(s) to '{output_file}':")
    for email in unique_emails:
        print(f"  - {email}")


if __name__ == "__main__":
    extract_emails(INPUT_FILE, OUTPUT_FILE)