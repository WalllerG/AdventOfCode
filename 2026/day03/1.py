with open('input.txt')as f:
    grid = [list(line.strip()) for line in f.readlines()]

R, C = len(grid), len(grid[0])
ans = 0

for x in range(R):
    for y in range(C):
        if grid[x][y] == "#":
            nx, ny = x, y
            while True:
                nx, ny = nx + 1, ny + 1
                if 0 <= nx < R and 0 <= ny < C:
                    if grid[nx][ny] == "#":
                        if grid[x][ny] == "#" and grid[nx][y] == "#":
                            ans  += 1
                else:
                    break

print(ans)