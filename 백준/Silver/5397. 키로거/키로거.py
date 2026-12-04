T = int(input())

for _ in range(T):
    input_list = list(input())

    left = []
    right = []

    for c in input_list:
        if c == '<':
            if left:
                right.append(left.pop())
        elif c == '>':
            if right:
                left.append(right.pop())
        elif c == '-':
            if left:
                left.pop()
        else:
            left.append(c)

    print(''.join(left + right[::-1]))