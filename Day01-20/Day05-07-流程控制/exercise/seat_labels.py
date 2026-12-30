line = int(input())
for i in range(1, line + 1):
    for j in range(1, i + 1):
        print(f'{i}排{j}号', end = '\t')
    print()
