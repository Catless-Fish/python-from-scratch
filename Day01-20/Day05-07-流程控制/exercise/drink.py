drink = int(input())
cup = int(input())
match drink:
    case 1 | 2:
        total = cup * 6
        print(f'应付{total:.2f}元')
    case 3:
        total = cup * 8
        print(f'应付{total:.2f}元')
    case 4:
        total = cup * 12
        print(f'应付{total:.2f}元')
    case _:
        print('没有这款饮品')

