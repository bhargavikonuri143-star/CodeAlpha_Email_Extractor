import re

# Open the input file
file = open("emails.txt", "r")
text = file.read()
file.close()

# Extract email addresses
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

# Save extracted emails
output = open("extracted_emails.txt", "w")

for email in emails:
    output.write(email + "\n")

output.close()

print("Email addresses extracted successfully!")

print("\nExtracted Emails:")
for email in emails:
    print(email)