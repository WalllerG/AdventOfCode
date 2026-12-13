import re
with open('input.txt')as f:
    data = f.readlines()

status = {(x, y): 0 for x in range(1000) for y in range(1000)}

for line in data:
    x1, y1, x2, y2 = list(map(int, re.findall(r"\d+", line)))
    instruction = line.split(" ")[0]
    if instruction == "toggle":
        for i in range(x2 - x1 + 1):
            for j in range(y2 - y1 + 1):
                status[(x1 + i, y1 + j)] = 0 if status[(x1 + i, y1 + j)] == 1 else 1
    else:   
        second_ins = line.split(" ")[1]
        if second_ins == "on":
            for i in range(x2 - x1 + 1):
                for j in range(y2 - y1 + 1):
                    status[(x1 + i, y1 + j)] = 1
        else:
            for i in range(x2 - x1 + 1):
                for j in range(y2 - y1 + 1):
                    status[(x1 + i, y1 + j)] = 0

print(sum(val for val in status.values() if val == 1))
