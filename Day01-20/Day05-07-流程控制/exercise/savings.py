goal = int(input())
saving = int(input())
save = int(input())
day = 0

while (saving < goal):
    saving += save
    day += 1

print(f'还需{day}天')
print(f'最终存款{saving}元')