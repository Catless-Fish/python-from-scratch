a = [1, 2, 3]
b = [1, 2, 3]
c = [3, 2, 1]
d = [1, 2, 4]
e = [1, 2, 3, 0]
f = [9]

print(a == b)
print(a != c)
print(a < d)
print(e > a)
print(f > e)
print(len(f) > len(e))
print(a[-1::-1]== c)
print(a == e[:3:])