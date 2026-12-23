import sys

input = sys.stdin.readline

T = int(input())

for _ in range(T):
    s = input()
    stack = []

    for c in s:
        if c == '(':
            stack.append(c)

        elif c == ')':
            if not stack or stack.pop() != '(':
                stack.append(c)
                break

    if stack:
        print('NO')
    else:
        print('YES')