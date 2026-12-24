import sys

input = sys.stdin.readline

n = int(input())

for i in range(1, n + 1):
    s = "*" * i
    print(f"{s:>{n}}")