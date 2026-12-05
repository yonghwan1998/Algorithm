from collections import deque

N, K = map(int, input().split())
answer = []

q = deque(n for n in range(1, N + 1))
cnt = 1

while q:
    temp = q.popleft()

    if cnt % K == 0:
        answer.append(temp)
    else:
        q.append(temp)

    cnt += 1

print('<' + ', '.join(map(str, answer)) + '>')