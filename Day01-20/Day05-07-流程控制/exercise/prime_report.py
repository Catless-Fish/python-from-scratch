is_prime = True
start = int(input())
end = int(input())
count = 0
sum = 0

for i in range(start, end+1):
    for j in range(2, int(i ** 0.5) + 1):
        if i % j == 0:
            is_prime = False
            break
    if is_prime == True and i != 1:
        count += 1
        sum += i
        print(i)
    
    
    is_prime = True

print(f'共{count}个，和为{sum}')