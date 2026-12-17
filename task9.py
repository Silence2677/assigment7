text = "apple ant bat ball cherry"
words = text.split()
grouped = {}

for word in words:
    first_letter = word[0]
    grouped.setdefault(first_letter, []).append(word)

print(grouped)