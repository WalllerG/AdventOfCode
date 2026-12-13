import re
from collections import defaultdict, deque
from math import sqrt
with open("input.txt")as f:
    data = f.read().split("\n")

lights = defaultdict(list)
for line in data:
    line = list(map(int, re.findall(r'\d+', line)))
    ID, connect = line[0], line[1:]
    for c in connect:
        lights[ID].append(c)
        lights[c].append(ID)

corner = []
for key, neighbour in lights.items():
    if len(neighbour) == 2:
        corner.append(key)

def bfs(start, end):
    q = deque([(start, 0)])
    seen = {start}
    while q:
        cur, d = q.popleft()
        if cur == end:
            return d
        for n in lights[cur]:
            if n not in seen:
                seen.add(n)
                q.append((n, d + 1))
    return -1

for l in lights.keys():
    d = bfs(l, corner[0])
    for c in corner:
        if bfs(l, c) != d:
            break
    else:
        print(l)