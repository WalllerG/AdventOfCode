with open("input.txt")as f:
    data = f.read().strip()

buttons = data.split(" ")
seen = set()
ans = 0

def compute(num, b):
    b = b[1:-1]                                  
    if b == "oct":
        return int(oct(num)[2:])
    if b == "bksp":
        s = str(num)
        return 0 if len(s) == 1 else int(s[:-1])
    if b[0] == "*":
        return num * int(b[1:])
    if b[0] == "/":
        return num // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(str(num).replace(a, c))
    return int(b) if num == 0 else int(str(num) + b)

for b1 in buttons:
    n = compute(0, b1)
    for b2 in buttons:
        n1 = compute(n, b2)    
        if n1 not in seen:
            ans += n1
            seen.add(n1)

for b1 in buttons:
    n = compute(0, b1)
    for b2 in buttons:
        n1 = compute(n, b2)
        for b3 in buttons:
            n2 = compute(n1, b3)
            if n2 not in seen:
                ans += n2
                seen.add(n2)

print(ans)