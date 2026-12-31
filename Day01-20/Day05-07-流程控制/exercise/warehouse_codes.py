start = int(input())
end = int(input())
count = 0
for i in range(start, end+1):
    ones = i % 10
    tens = i // 10 % 10
    hundreds = i // 100
    if hundreds == ones and tens % 2 == 0:
        print(i)
        count += 1
print(f'共{count}个')