n = int(input())
a = list(map(int, input().split()))
x = int(input())

answer = 0

a.sort()

left = 0
right = n - 1

while left < right:
    current_sum = a[left] + a[right]

    if current_sum == x:
        answer += 1
        left += 1
        right -= 1
    elif current_sum < x:
        left += 1
    else:
        right -= 1

print(answer)