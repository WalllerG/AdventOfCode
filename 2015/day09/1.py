from collections import defaultdict
with open('input.txt')as f:
    data = f.readlines()

memo = defaultdict(list)
ans =  10 ** 9

for line in data:
    start, end, distance = line.split(" ")[0], line.split(" ")[2], int(line.split(" ")[-1])
    memo[start].append((end, distance))
    memo[end].append((start, distance))

print(memo)

def dfs(start, dis, lst, seen):
    seen.add(start)
    for target, distance in memo[start]:
        if target not in seen:
            dfs(target, dis + distance, lst, seen)
        elif len(seen) == len(memo) :
            lst.append(dis)
            break
    seen.remove(start)
    return lst

for city in memo.keys():
    ans = min(ans, min(dfs(city, 0, [], seen=set())))

print(ans)