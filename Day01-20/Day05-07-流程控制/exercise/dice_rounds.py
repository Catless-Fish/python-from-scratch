import random
round = 0
score = 0

while round < 3:
    goal = int(input())
    if goal < 1 or goal > 6:
        print('目标无效')
        continue
    else:
        round += 1
        count = 0
        is_goal = False
        while count < 3:
            count += 1
            num = random.randrange(1, 7)
            print(f'掷出{num}点')
            if num == goal:
                print(f'第{round}轮命中')
                score += 1
                is_goal = True
                break
        if is_goal == False:
            print(f'第{round}轮未命中')

print(f'总分{score}分')
        
        