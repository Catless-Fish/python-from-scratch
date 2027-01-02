n = int(input())
x = int(input())

first = list(range(1, n+1))
second = [2, 5]
total = first + second
print(total)
print(f'未找到：{x not in total}')