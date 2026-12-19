# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 1 | Question: 1.2

text = input("Enter a paragraph: ")
email = input("Enter email: ")
password = input("Enter password: ")

words = text.split()
print("\nWord count:", len(words))
print("Sentence count:", text.count(".") + text.count("!") + text.count("?"))

upper = lower = digit = space = special = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    elif ch == " ":
        space += 1
    else:
        special += 1
print("Uppercase:", upper, "Lowercase:", lower, "Digits:", digit,
      "Spaces:", space, "Special:", special)

print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]])
print("Reversed words:", [w[::-1] for w in words])

# masked email using slicing
name, domain = email.split("@")
print("Masked email:", name[0] + "*" * (len(name) - 1) + "@" + domain)

# password check (5 rules)
score = 0
if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and c != " " for c in password):
    score += 1
if " " not in password:
    score += 1
print("Password strength:", score, "/ 5")
