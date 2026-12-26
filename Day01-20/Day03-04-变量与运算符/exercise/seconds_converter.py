total_second = int(input('请输入总秒数：')) 
hour = total_second // 3600
minute = (total_second - hour * 3600) // 60
second = total_second - hour * 3600 - minute * 60
print(f'{hour}小时{minute}分钟{second}秒')