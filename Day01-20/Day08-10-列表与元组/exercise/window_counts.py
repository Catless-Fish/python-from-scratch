total = int(input())
counters = [0] * 4
Total = 0
for i in range(total):
    num = int(input())
    counters[num - 1] += 1
    

for i in range(len(counters)):
    Total += counters[i]
    print(f'{i+1}号窗口：{counters[i]}人，占比{counters[i] / total * 100 :.2f}%')

print(f'核对总数：{Total}人')
