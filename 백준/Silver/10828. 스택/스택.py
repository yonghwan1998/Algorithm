N = int(input())
stack = []

for _ in range(N):
    list_input = list(input().split())

    if list_input[0] == 'push':
        stack.append(int(list_input[1]))

    elif list_input[0] == 'pop':
        if not stack:
            print(-1)
            continue

        print(stack.pop())

    elif list_input[0] == 'size':
        print(len(stack))

    elif list_input[0] == 'empty':
        if stack:
            print(0)
        else:
            print(1)

    elif list_input[0] == 'top':
        if not stack:
            print(-1)
            continue

        print(stack[-1])