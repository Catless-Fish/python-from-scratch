import random
rest = 1000

first_point = 0
while rest > 0:
    

    print(f'当前余额：{rest}元')
    
    bet = int(input('请输入下注金额：'))

    while rest - bet < 0 or bet <= 0:
        print('下注金额无效，请重新输入。')
        bet = int(input('请输入下注金额：'))

    rest -= bet
    count = 0
    while True:
        count += 1
        one = random.randrange(1, 7)
        two = random.randrange(1, 7)
        num = one + two
        print(f'玩家摇出了{num}点')
        if count == 1:
            if num == 7 or num == 11:
                print('玩家胜！')
                rest += 2 * bet
                break
            elif num == 2 or num == 3 or num == 12:
                print('庄家胜！')
                break
            else:
                first_point = num
                continue
        else:
            if num == 7:
                print('庄家胜！')
                break
            elif num == first_point:
                print('玩家胜！')
                rest += 2 * bet
                break
            else:
                continue

print('游戏结束')
