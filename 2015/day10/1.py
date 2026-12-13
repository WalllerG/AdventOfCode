from itertools import groupby

def step(s):
    return ''.join(str(len(list(run))) + digit for digit, run in groupby(s))

s = '1113222113'
for _ in range(40):
    s = step(s)
print(len(s))