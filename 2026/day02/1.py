with open('input.txt')as f:
    program = f.read().strip()

road = ['r', 'o', 'y', 'g', 'b', 'v']
cur = 0
ans = 0

for char in program:
    travel = 0
    while road[cur] != char:
        cur = (cur + 1) % len(road)
        travel += 1
    if travel == 0:
        travel += 6
    ans += travel

print(ans)