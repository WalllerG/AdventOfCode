import re
from collections import defaultdict, deque
from fractions import Fraction as F

with open("input.txt") as f:
    text = f.read().strip()

lights = defaultdict(set)
for line in text.split("\n"):
    nums = list(map(int, re.findall(r'\d+', line)))
    for c in nums[1:]:
        lights[nums[0]].add(c)
        lights[c].add(nums[0])

def dists(s):
    d = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in lights[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d

corners = [k for k, v in lights.items() if len(v) == 2]
A = corners[0]
dA = dists(A)
side = min(dA[c] for c in corners if c != A)
B = next(c for c in corners if dA[c] == side)
dB = dists(B)
grid = {v: ((dA[v] - dB[v] + side) // 2, (dA[v] + dB[v] - side) // 2) for v in lights}

anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
g1, g2, g3 = grid[1], grid[2], grid[3]
r1, r2, r3 = anchors[1], anchors[2], anchors[3]

a, c = g2[0] - g1[0], g2[1] - g1[1]
b, d = g3[0] - g1[0], g3[1] - g1[1]
det = F(a * d - b * c)
inv = [[d / det, -b / det], [-c / det, a / det]]
R = [[r2[0] - r1[0], r3[0] - r1[0]],
     [r2[1] - r1[1], r3[1] - r1[1]]]
M = [[sum(R[i][k] * inv[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

gx, gy = grid[2026][0] - g1[0], grid[2026][1] - g1[1]
x = r1[0] + M[0][0] * gx + M[0][1] * gy
y = r1[1] + M[1][0] * gx + M[1][1] * gy
print(f"{x},{y}")