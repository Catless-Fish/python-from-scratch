pencil = int(input())
eraser = int(input())
num_1 = max(pencil, eraser)
num_2 = min(pencil, eraser)
while (num_2 != 0):
    num_1, num_2 = num_2, num_1 % num_2
mod_pencil = int(pencil / num_1)
mod_eraser = int(eraser / num_1)

print(f'最多{num_1}包')
print(f'每包铅笔{mod_pencil}支')
print(f'每包橡皮{mod_eraser}块')
