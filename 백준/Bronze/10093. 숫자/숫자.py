import sys

input = sys.stdin.readline

n1, n2 = map(int, input().split())
A = min(n1, n2)
B = max(n1, n2)

if A == B:
    print(0)
else:
    print(B - A - 1)
for n in range(A + 1, B):
    print(n, end=' ')