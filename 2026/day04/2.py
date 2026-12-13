with open("input.txt")as f:
    data = f.readlines()

ans = 0
final = ""
for line in data:
    final += line.strip()

final = list(final)
found = True
group = 1
while found:
    index = 0
    memo = {}
    valid = True
    while valid:
        cur = final[index:index+group]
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
        if index >= len(final) and valid:
            print(group)
            found = False
            break
