from string import ascii_lowercase

answer = 0

s1 = input()
s2 = input()

alphabet = dict.fromkeys(ascii_lowercase, 0)

for c1 in s1:
    alphabet[c1] += 1

for c2 in s2:
    alphabet[c2] -= 1

answer = sum(abs(cnt) for cnt in alphabet.values())

print(answer)