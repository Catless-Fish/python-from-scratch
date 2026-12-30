day = int(input())
total = 0
reach = 0
for i in range(day):
    num = int(input())
    if num >= 20:
        reach += 1
    total += num
print(f'共读{total}页')
print(f'达标{reach}天')
print(f'日均{total / day:.2f}页')