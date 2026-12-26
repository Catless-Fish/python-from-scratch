money = float(input('请输入消费金额：'))
if_member = int(input('是否为会员（1/0）：'))
if_off = money >= 500 and if_member == 1 or money >= 1000
print(f'是否享受优惠：{if_off}')