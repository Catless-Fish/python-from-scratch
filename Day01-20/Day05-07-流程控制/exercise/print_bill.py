valid = 0
sum = 0
while True:
    num = int(input())
    match num:
        case 1:
            page = int(input())
            if page <= 0:
                print('页数无效')
                continue
            sum += 0.2 * page
            valid += 1
        case 2:
            page = int(input())
            if page <= 0:
                print('页数无效')
                continue
            sum += 1.5 * page
            valid += 1
        case 0:
            break
        case _:
            print('编号无效')

print(f'有效{valid}笔')
print(f'应付{sum:.2f}元')