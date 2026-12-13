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

reach = {0}
stack = [0]
while stack:
    n = stack.pop()
    for b in buttons:
        m = compute(n, b)
        if m > 9999:          
            continue
        if m not in reach:
            reach.add(m)
            stack.append(m)

print(sum(reach))