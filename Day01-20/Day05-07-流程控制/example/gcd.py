num_1 = int(input('请输入第一个正整数：'))
num_2 = int(input('请输入第二个正整数：'))
num = min(num_1, num_2)
gcd = 0
for i in range(1, num + 1):
    if num_1 % i == 0 and num_2 % i == 0:
        gcd = i
print(f'最大公约数：{gcd}')

gcd = 0
for i in range(num, 0, -1):
    if num_1 % i == 0 and num_2 % i == 0:
        gcd = i
        break
print(f'最大公约数：{gcd}')

gcd = 0
while(num_2 != 0):
    num_1, num_2 = num_2, num_1 % num_2
print(f'最大公约数：{num_1}')