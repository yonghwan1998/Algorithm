import sys

input = sys.stdin.readline

N = int(input())
towers = list(map(int, input().split()))

stack = []
answer = []

for i, tower in enumerate(towers, start = 1):

    while stack and stack[-1][1] < tower:
        stack.pop()
    
    if stack:
        answer.append(stack[-1][0])
    else:
        answer.append(0)
    
    stack.append((i, tower))

print(*answer)