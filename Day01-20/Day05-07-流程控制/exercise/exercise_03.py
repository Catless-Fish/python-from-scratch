a = float(input('a = '))
b = float(input('b = '))
c = float(input('c = '))
if a + b > c and a + c > b and b + c > a:

    s = (a + b + c) / 2
    S = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    print(f'周长：{(C := s * 2):.1f}')
    print(f'面积：{S :.1f}')
else:
    print('不能构成三角形')
