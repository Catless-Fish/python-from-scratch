scores_1 = [3, 5, 7]
scores_2 = [0] * 3
for i in range(3):
    scores_2[i] = int(input())
round = 0
if scores_1 > scores_2:
    print('甲胜')
elif scores_1 < scores_2:
    print('乙胜')
else:
    print('平局')
print(f'记录不同：{scores_1 != scores_2}')