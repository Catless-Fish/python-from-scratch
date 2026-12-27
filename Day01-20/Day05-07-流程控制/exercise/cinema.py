ticket = int(input())
num = int(input())
is_student = int(input())
if num > ticket:
    print(f'余票不足')
else:
    if is_student == 1 or num >= 3:
        price = 25
    else:
        price = 35
    total = price * num
    print(f'应付{total:.2f}元')
    ticket -= num
    print(f'剩余{ticket}张')
