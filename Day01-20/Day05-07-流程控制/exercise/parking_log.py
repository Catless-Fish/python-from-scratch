valid = 0
invalid = 0
car_num = 0
while True:
    num = int(input())
    if num == 1:
        valid += 1
        car_num += 1
    elif num == 2 and car_num > 0:
        valid += 1
        car_num -= 1
    elif num == 0:
        break
    else:
        invalid += 1
        continue

print(f'场内{car_num}辆')
print(f'有效{valid}条')
print(f'无效{invalid}条')