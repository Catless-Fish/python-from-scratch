buy = int(input())
money = int(input())
is_valid = False
count = 0

for x in range(0, money // 5 + 1):
    for y in range(0, money // 3 + 1):
        z = buy - x - y
        if x * 5 + y * 3 + z != money or z < 0:
            continue
        else:
            print(f'笔记本{x}本，签字笔{y}支，橡皮{z}块')
            count += 1

print(f'共{count}种')