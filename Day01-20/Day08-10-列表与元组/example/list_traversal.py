scores = [85, 92, 58, 76, 100, 45, 90, 63, 88, 60]

for i in range(len(scores)):
    print(f'第{i+1}名学生：{scores[i]}分')

total = 0
num_pass = 0
num_fail = 0
num_excellent = 0


for score in scores:
    total += score
    if score >= 60:
        num_pass += 1
        if score >= 90:
            num_excellent += 1
    else:
        num_fail += 1

average = total / len(scores)
per = num_pass / len(scores) * 100
print(f'总成绩：{total}分')
print(f'平均成绩：{average:.2f}分')
print(f'及格人数：{num_pass}人')
print(f'不及格人数：{num_fail}人')
print(f'优秀人数：{num_excellent}人')
print(f'及格率：{per:.2f}%')