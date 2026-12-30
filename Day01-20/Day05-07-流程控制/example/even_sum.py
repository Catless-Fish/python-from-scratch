total = 0
for i in range(1, 101):
    if i % 2 == 0:
        total += i
print(total)

Total = 0
for i in range(2, 101, 2):
    Total += i
print(Total)

print(sum(range(2, 101, 2)))