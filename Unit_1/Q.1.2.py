# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 1
# Question: 1.2

text = input("Enter a paragraph: ")
email = input("Enter email: ")
phone = input("Enter phone number: ")
password = input("Enter password: ")

# count characters
upper = 0
lower = 0
digits = 0
spaces = 0
special = 0
sentences = 0

for ch in text:
    if ch.isupper():
        upper = upper + 1
    elif ch.islower():
        lower = lower + 1
    elif ch.isdigit():
        digits = digits + 1
    elif ch == " ":
        spaces = spaces + 1
    else:
        special = special + 1

    if ch == "." or ch == "!" or ch == "?":
        sentences = sentences + 1

words = text.split()

print("\n----- TEXT REPORT -----")
print("Total words:", len(words))
print("Total sentences:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

# palindrome words
print("Palindrome words:", end=" ")
for word in words:
    w = word.strip(".,!?;:").lower()
    if len(w) > 1 and w == w[::-1]:
        print(w, end=" ")
print()

# reversed words
print("Reversed words:", end=" ")
for word in words:
    print(word[::-1], end=" ")
print()

# masking
at = email.find("@")
masked_email = email[0] + "*" * (at - 1) + email[at:]
masked_phone = "*" * (len(phone) - 4) + phone[-4:]
print("Masked email:", masked_email)
print("Masked phone:", masked_phone)

# password check
has_upper = False
has_lower = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    elif ch != " ":
        has_symbol = True

score = 0
print("\n----- PASSWORD AUDIT -----")

if len(password) >= 10:
    score = score + 1
    print("Length >= 10: PASS")
else:
    print("Length >= 10: FAIL")

if has_upper and has_lower:
    score = score + 1
    print("Mixed case: PASS")
else:
    print("Mixed case: FAIL")

if has_digit:
    score = score + 1
    print("Has digit: PASS")
else:
    print("Has digit: FAIL")

if has_symbol:
    score = score + 1
    print("Has symbol: PASS")
else:
    print("Has symbol: FAIL")

if " " not in password:
    score = score + 1
    print("No spaces: PASS")
else:
    print("No spaces: FAIL")

print("Strength score:", score, "/ 5")
if score <= 2:
    print("Password is Weak")
elif score <= 4:
    print("Password is Medium")
else:
    print("Password is Strong")