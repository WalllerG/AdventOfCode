from collections import Counter
with open("input.txt")as f:
    data = f.readlines()

nums = Counter([int(line) for line in data])
ans = [key for key, count in nums.most_common()][-3:]
print(ans[0] * ans[1] * ans[2])