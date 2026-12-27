number = int(input())
box = number // 6
print(f'装满{box}盒')
if number % 6 == 0:
    print('正好装完')
else:
    print(f'剩余{number % 6}个')