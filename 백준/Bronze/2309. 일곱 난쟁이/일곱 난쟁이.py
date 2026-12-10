import sys

input = sys.stdin.readline

answer = []
dwarfs = [int(input()) for _ in range(9)]

for _ in range(9):
    temp = dwarfs.pop(0)

    for _ in range(8):
        temp2 = dwarfs.pop(0)

        if sum(dwarfs) == 100:
            answer = dwarfs.copy()
            break

        dwarfs.append(temp2)

    if answer:
        break

    dwarfs.append(temp)

answer.sort()
print('\n'.join(map(str, answer)))