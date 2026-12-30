import random
count = 0
num = random.randrange(1, 11)

for i in range(1, 4):
    guess = int(input())
    count += 1
    if guess == num:
        print('猜对了')
        break

    if count == 3:
        print(f'机会用完，答案是{num}')
        break

    if guess > num:
        print('小一点')
    else:
        print('大一点')
    
print(f'共猜{count}次')