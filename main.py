# 1
matn = input()
count = 0
for c in matn:
    if c.isdigit():
        count += 1
print(count)

# 2
matn = input()
count = 0
for c in matn:
    if c.isalpha():
        count += 1
print(count)

# 3
matn = input()
new_text = ""
for c in matn:
    if c.lower() not in "aeiou":
        new_text += c
print(new_text)

# 4
matn = input()
words = matn.split()
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print(longest)

# 5
matn = input()
result = ""
for c in matn:
    if c.isupper():
        result += c.lower()
    else:
        result += c.upper()
print(result)
