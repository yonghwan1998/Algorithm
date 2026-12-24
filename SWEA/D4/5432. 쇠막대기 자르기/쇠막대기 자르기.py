T = int(input())

for test_case in range(1, T + 1):
    s = input()
    answer = 0
    stack = []
    
    for i, c in enumerate(s):
        if c == '(':
            stack.append(c)
            
        elif c == ')':
            stack.pop()
            
            if s[i - 1] == '(':
                answer += len(stack)
            elif s[i - 1] == ')':
                answer += 1
    
    print(f"#{test_case} {answer}")