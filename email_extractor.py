import re

# read the input file
with open("input.txt", "r") as file:
    text = file.read()

# find all email addresses
emails = re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", text)

# remove duplicates, keeping the order
emails = list(dict.fromkeys(emails))

# save them to another file
with open("emails.txt", "w") as file:
    for email in emails:
        file.write(email + "\n")

print("Found", len(emails), "email addresses:")
for email in emails:
    print(email)