import re

def extract_emails():
    with open("data.txt", "r") as file:
        text = file.read()

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

    with open("emails.txt", "w") as f:
        for email in emails:
            f.write(email + "\n")

    print("✔️ Emails extracted and saved to emails.txt")

if __name__ == "__main__":
    extract_emails()
