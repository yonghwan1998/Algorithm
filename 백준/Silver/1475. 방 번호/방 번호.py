dict_num = {
    '0': 1,
    '1': 1,
    '2': 1,
    '3': 1,
    '4': 1,
    '5': 1,
    '6': 2,
    '7': 1,
    '8': 1,
}

target = input()
answer = 1

for s in target:
    if s == '9':
        s = '6'

    if dict_num.get(s) == 0:
        dict_num = {k: v + 1 for k, v in dict_num.items()}
        dict_num['6'] += 1
        answer += 1

    dict_num[s] -= 1

print(answer)