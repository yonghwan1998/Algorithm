dict_dice = {
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0,
    6: 0,
}

list_dice = list(map(int, input().split()))

for dice in list_dice:
    dict_dice[dice] += 1

dict_dice = sorted(dict_dice.items(), key=lambda x: (x[1], x[0]), reverse=True)

if dict_dice[0][1] == 3:
    print(10000 + dict_dice[0][0] * 1000)
elif dict_dice[0][1] == 2:
    print(1000 + dict_dice[0][0] * 100)
else:
    print(dict_dice[0][0] * 100)