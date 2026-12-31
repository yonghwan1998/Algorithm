import sys

input = sys.stdin.readline

N = int(input())

for i in range(N):
    for j in range(1, N + i + 1):
        if N - i <= j <= N + i:
            print("*", end='')
        else:
            print(' ', end='')
    print()