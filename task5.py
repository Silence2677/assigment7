s1 = "listen"
s2 = "silent"

counts1 = {}
counts2 = {}

for char in s1:
    counts1[char] = counts1.get(char, 0) + 1

for char in s2:
    counts2[char] = counts2.get(char, 0) + 1

if counts1 == counts2:
    print("Anagram")
else:
    print("Not Anagram")