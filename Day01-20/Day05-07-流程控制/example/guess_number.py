import random
num = random.randrange(1, 101)

count = 0
while True:
    guess = int(input('请输入你猜测的数字：'))
    count += 1
    if guess > num:
        print('小一点')
    elif guess < num:
        print('大一点')
    else:
        print('猜对了')
        break
print(f'你一共猜了{count}次')