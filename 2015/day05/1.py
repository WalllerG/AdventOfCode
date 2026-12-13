with open('input.txt')as f:
    data = f.readlines()

ans = 0
for line in data:
    if any (com in line for com in ['ab', 'cd', 'pq', 'xy']):
        continue
    if line.count('a') + line.count('e') + line.count('i') + line.count('o') + line.count('u') >= 3:
        start = line[0]
        for char in line[1:]:
            if char == start:
                ans += 1 
                break
            else:
                start = char
print(ans)