import sys

input = sys.stdin.readline

while True:
    sentence = input().rstrip('\n')

    if sentence == '.':
        break

    stack = []

    for c in sentence:
        if c in ('(', '['):
            stack.append(c)

        elif c == ')':
            if not stack or not stack.pop() == '(':
                print('no')
                break

        elif c == ']':
            if not stack or not stack.pop() == '[':
                print('no')
                break
    else:
        print('no' if stack else 'yes')