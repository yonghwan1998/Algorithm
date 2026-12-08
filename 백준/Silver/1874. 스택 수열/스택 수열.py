import sys

input = sys.stdin.readline

n = int(input())
answer = []
stack = []
num = 1

for _ in range(n):
    target = int(input())

    while num <= target:
        stack.append(num)
        answer.append('+')
        num += 1

    if stack and stack[-1] == target:
        stack.pop()
        answer.append('-')
    else:
        print('NO')
        break
else:
    print('\n'.join(answer))