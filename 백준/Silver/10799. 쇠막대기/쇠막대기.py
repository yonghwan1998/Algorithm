import sys

input = sys.stdin.readline

s = input()
stack = []
answer = 0

for i, c in enumerate(s):
    if c == '(':
        stack.append(c)
        
    elif c == ')':
        stack.pop()

        if s[i - 1] == '(':
            answer += len(stack)
                
        elif s[i - 1] == ')':
            answer += 1
            
print(answer)