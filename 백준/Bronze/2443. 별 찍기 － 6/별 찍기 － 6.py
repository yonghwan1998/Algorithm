import sys

input = sys.stdin.readline

N = int(input())

for n in range(N):
    for i in range(1, N * 2 - n):
        if n >= i:
            print(' ', end='')
        else:
            print('*', end='')
    print()