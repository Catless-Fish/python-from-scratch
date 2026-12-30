num = int(input())
isprime = True
if num < 4:
    print('无法排成多行')
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print('可以排成多行')
            isprime = False
            break

    if isprime == True:
        print('无法排成多行')