frames = [12, 19, 25, 36, 44, 58, 63, 79]
s = int(input())
t = int(input())
clip = frames[s-1:t]
print(clip)

print(clip[-1::-2])
print(frames)