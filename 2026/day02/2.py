from collections import Counter
with open('input.txt')as f:
    program = f.read().strip()

road = ['r', 'o', 'y', 'g', 'b', 'v']
counts = Counter(program)
cur = 0
ans = 0
new_program = ""

for char in ['r','v','b','g','y','o']:
    new_program += counts[char] * char

for char in new_program:
    travel = 0
    while road[cur] != char:
        cur = (cur + 1) % len(road)
        travel += 1
    if travel == 0:
        travel += 6
    ans += travel

print(ans)