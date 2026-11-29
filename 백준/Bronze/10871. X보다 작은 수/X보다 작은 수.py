N, X = map(int, input().split())
A = list(map(int, input().split()))

list_answer = list(filter(lambda a: a < X, A))

print(*list_answer)