good = input()
danjia = float(input())
mount = int(input())
total = danjia * mount
print(f'{good} 合计{total:.2f}元')
if mount >= 3:
    print('赠送购物袋')
print('谢谢惠顾')
