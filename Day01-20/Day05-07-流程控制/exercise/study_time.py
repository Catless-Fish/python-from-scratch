morning = int(input())
afternoon = int(input())
total = morning + afternoon
hour = total // 60
minute = total % 60
print(f'今天学习了{hour}小时{minute}分钟')
if total >= 90:
    print('超额完成')
elif total >= 30:
    print('完成目标')
else:
    print('继续加油')