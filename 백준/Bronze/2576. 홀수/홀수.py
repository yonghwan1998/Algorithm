import sys

input = sys.stdin.readline

list_odd = []

for _ in range(7):
    n = int(input())

    if n % 2 == 1:
        list_odd.append(n)

if not list_odd:
    print(-1)
else:
    print(sum(list_odd))
    print(min(list_odd))