# 남학생은 남학생끼리 같은 방
# 같은 학년끼리 같은 방
# 조건에 맞는 모든 학생을 배정하기 위해 필요한 방의 최소 개수
answer = 0

# N: 학생 수, K: 한 방에 배정할 수 있는 최대 인원 수
N, K = map(int, input().split())

dict_student = {
    1: [0, 0],
    2: [0, 0],
    3: [0, 0],
    4: [0, 0],
    5: [0, 0],
    6: [0, 0]
}

for _ in range(N):
    # S: 성별(0: 여학생, 1: 남학생), Y: 학년(1 - 6)
    S, Y = map(int, input().split())

    dict_student.get(Y)[S] += 1

for grade in dict_student.values():
    for cnt in grade:
        if cnt == 0:
            continue
        elif cnt > K:
            req_room = cnt // K + 1
            answer += req_room
        else:
            answer += 1

print(answer)