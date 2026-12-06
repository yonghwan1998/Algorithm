import sys

input = sys.stdin.readline

N = int(input())
stack = []

for _ in range(N):
    command = input().split()

    if command[0] == 'push':
        stack.append(int(command[1]))

    elif command[0] == 'pop':
        if not stack:
            print(-1)
            continue

        print(stack.pop())

    elif command[0] == 'size':
        print(len(stack))

    elif command[0] == 'empty':
        if stack:
            print(0)
        else:
            print(1)

    elif command[0] == 'top':
        if not stack:
            print(-1)
            continue

        print(stack[-1])