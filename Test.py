word = "programming"
vowels = "aeiou"
i = 0
v = 0
c = 0

while i < len(word):
    ch = word[i]
    i += 2
    
    if ch in vowels:
        v += 1
        continue
        
    if ch == "m":
        break
    c += 1

print(i, v, c)
