with open("input.txt")as f:
    data = f.readlines()

ans = 0

for line in data:
    line = list(line.strip())
    if line.count("?") == len(line) or line.count("?") == len(line) - 1:
        ans += 1
    else:
        found = True
        group = 1
        while found:
            index = 0
            memo = {}
            valid = True
            while valid:
                cur = line[index:index+group]
                for i, char in enumerate(cur):
                    if char != '?':
                        if i not in memo.keys():
                            memo[i] = char
                        else:
                            if memo[i] != char:
                                group += 1
                                valid = False
                                break
                index += group
                if index >= len(line) and valid:
                    ans += group
                    found = False
                    break

print(ans)