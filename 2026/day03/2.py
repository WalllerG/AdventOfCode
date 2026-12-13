with open('input.txt') as f:
    grid = [line.strip() for line in f]

trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}

count = 0
for x1, y1 in trees:
    for x2, y2 in trees:
        if (x1, y1) == (x2, y2):
            continue
        dx, dy = x2 - x1, y2 - y1
        if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
            count += 1

print(count // 4)