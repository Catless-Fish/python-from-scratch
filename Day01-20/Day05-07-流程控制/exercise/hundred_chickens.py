for x in range(0, 21):
    for y in range(0, 34):
        z = 100 - x - y
        if z % 3 != 0 or 100 - 5 * x - 3 *  y - z / 3 != 0:
            continue
        else:
            print(f'公鸡：{x}只，母鸡：{y}只，小鸡：{100 - x - y}只')