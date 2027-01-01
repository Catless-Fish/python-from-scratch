import random
times = int(input())

counters = [0] * 6
record = 0

for i in range(1, times + 1):
    
    num = random.randrange(1, 7)
    counters[num - 1] += 1


for i in range(6):
    percentage = counters[i] / times
    record += counters[i]
    print(f'{i+1}点出现了{counters[i]}次，出现频率为{(percentage * 100):.2f}%')

print(f'总计：{record}次')