A = int(input())
B = int(input())
C = int(input())

num_cnt = [0] * 10

target = str(A * B * C)

for c in target:
    num_cnt[int(c)] += 1

for n in num_cnt:
    print(n)