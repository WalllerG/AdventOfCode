with open('input.txt')as f:
    data = f.readlines()

ans = 0
for line in data:
    memo = {}
    A = False
    for i in range(len(line)-1):
        if (line[i] + line[i+1]) not in memo:
            memo[line[i] + line[i+1]] = [i, i+1]
        else:
            if i in memo[line[i] + line[i+1]] or i + 1 in memo[line[i] + line[i+1]]:
                continue
            else:
                A = True
    for i in range(1, len(line)-1):
        if line[i-1] == line[i+1] and A:
            ans += 1
            break
print(ans)