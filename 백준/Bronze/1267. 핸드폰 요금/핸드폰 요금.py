import sys

input = sys.stdin.readline

N = int(input())
calls = list(map(int, input().split()))

answer_Y = 0
answer_M = 0

for call in calls:
    answer_Y += 10 * (call // 30 + 1)
    answer_M += 15 * (call // 60 + 1)

if answer_Y == answer_M:
    print(f'Y M {answer_Y}')
elif answer_Y < answer_M:
    print(f'Y {answer_Y}')
elif answer_Y > answer_M:
    print(f'M {answer_M}')