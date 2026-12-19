import sys

input = sys.stdin.readline

cards = [i for i in range(1, 21)]

for _ in range(10):
    a, b = map(int, input().split())

    front = cards[:a - 1]
    target = cards[a - 1:b]
    target.reverse()
    rear = cards[b:]

    cards = front + target + rear

print(*cards)