import sys

input = sys.stdin.readline

N = int(input())
buildings = []
stack = []
answer = 0

for _ in range(N):
    buildings.append(int(input()))

for building in buildings:

    while stack and stack[-1] <= building:
        stack.pop()

    if stack:
        answer += len(stack)

    stack.append(building)

print(answer)