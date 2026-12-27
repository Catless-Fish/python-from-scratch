height = float(input('请输入身高：'))
weight = float(input('请输入体重：'))
bmi = weight / height ** 2
print(f'你的BMI为{bmi:.2f}')
if bmi < 18.5:
    print('体重过轻')
elif bmi < 24:
    print('体重正常')
elif bmi < 27:
    print('体重过重')
elif bmi < 30:
    print('轻度肥胖')
elif bmi < 35:
    print('中度肥胖')
else:
    print('重度肥胖')
print('检测结束。')