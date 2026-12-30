i = 1
while True:
    if i > 20:
        break
    if i % 3 == 0:
        i += 1
        continue
    print(i)
    i += 1
print('循环结束')