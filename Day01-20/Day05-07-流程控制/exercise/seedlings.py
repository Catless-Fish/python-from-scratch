a = 2
b = 3
n = int(input())
sum = a
print(a, end = ' ')
for i in range(1, n):
    a, b = b, a + b
    print(a, end = ' ')
    sum += a
print()
print(f'累计{sum}株')