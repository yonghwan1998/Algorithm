for _ in range(3):
    list_input = list(map(int, input().split()))

    sum_input = sum(list_input)

    # 배: 0, 등: 1
    # 도: 3
    # 개: 2
    # 걸: 1
    # 윳: 0
    # 모: 4
    if sum_input == 3:
        print('A')

    elif sum_input == 2:
        print('B')

    elif sum_input == 1:
        print('C')

    elif sum_input == 0:
        print('D')

    else:
        print('E')