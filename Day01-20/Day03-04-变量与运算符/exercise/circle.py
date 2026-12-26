import math
R = float(input('请输入圆的半径为：'))
C = 2 * math.pi * R
S = math.pi * R ** 2
print(f'圆的周长为：{C:.2f}')
print(f'圆的面积为：{S:.2f}')