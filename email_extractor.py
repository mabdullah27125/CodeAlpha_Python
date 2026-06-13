
import re

print("=" * 40)
print("      EMAIL EXTRACTOR TOOL")
print("=" * 40)

try:
    with open("input.txt", "r") as file:
        content = file.read()

    emails = re.findall(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        content
    )

    with open("extracted_emails.txt", "w") as output:
        for email in emails:
            output.write(email + "\n")

    print(f"\nTotal Emails Found: {len(emails)}")
    print("Saved to extracted_emails.txt")

except FileNotFoundError:
    print("input.txt not found.")