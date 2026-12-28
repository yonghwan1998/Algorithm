import sys

input = sys.stdin.readline

s = input()
answer = 0
stack = []
temp = 1

for i, c in enumerate(s):
    if c == '(':
        stack.append(c)
        temp *= 2
        
    elif c == '[':
        stack.append(c)
        temp *= 3
        
    elif c == ')':
        if not stack or stack[-1] != '(':
            answer = 0
            break

        if s[i - 1] == '(':
            answer += temp
        temp //= 2
        stack.pop()
        

    elif c == ']':
        if not stack or stack[-1] != '[':
            answer = 0
            break

        if s[i - 1] == '[':
            answer += temp
        temp //= 3
        stack.pop()

if stack:
    answer = 0

print(answer)