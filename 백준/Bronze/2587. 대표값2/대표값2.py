import sys

input = sys.stdin.readline

list_number = []

for _ in range(5):
    list_number.append(int(input()))
    
print(int(sum(list_number) / 5))
list_number.sort()
print(list_number[2])