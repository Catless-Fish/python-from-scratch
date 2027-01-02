minutes = [0, 15, 30, 45, 60, 30, 20]
total = 0
qualified_days = 0
target = int(input())
for i in range(len(minutes)):
    if minutes[i] >= target:
        print(f'第{i+1}天：{minutes[i]}分钟')
        
   
for minute in minutes:
    total += minute
    if minute >= target:
        qualified_days += 1
    
print(f'总时长：{total}分钟')
print(f'达标：{qualified_days}天')
print(f'日均：{total / len(minutes) :.2f}分钟')
print(f'达标率：{qualified_days / len(minutes) *100 :.2f}%')