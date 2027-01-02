steps = [3200, 4100, 5800, 6300, 7200, 8500, 9000]
d = int(input())
new_step = int(input())
print(f'原步数：{steps[d-1]}步')
steps[d-1] = new_step
print(steps)
print(f'最后一天：{steps[-1]}步')