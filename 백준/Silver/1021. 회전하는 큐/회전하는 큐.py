import sys
from collections import deque

input = sys.stdin.readline

N, M = map(int, input().split())
q = deque(i for i in range(1, N + 1))
cnt = 0
targets = deque(list(map(int, input().split())))

while targets:
    if q[0] == targets[0]:
        q.popleft()
        targets.popleft()

    elif q.index(targets[0]) <= len(q) // 2:
        q.append(q.popleft())
        cnt += 1

    elif q.index(targets[0]) > len(q) // 2:
        q.appendleft(q.pop())
        cnt += 1

print(cnt)