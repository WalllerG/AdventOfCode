with open('input.txt')as f:
    data = [line.strip() for line in f.readlines()]

identifier = {}

def has(x):
    return x.isdigit() or x in identifier

def val(x):
    return int(x) if x.isdigit() else identifier[x]

while data:
    line = data.pop(0)
    if "AND" in line:
        left, right, target = line.split(' ')[0], line.split(' ')[2], line.split(' ')[-1]
        if not (has(left) and has(right)):
            data.append(line)
        else:
            identifier[target] = val(left) & val(right)
    elif "OR" in line:
        left, right, target = line.split(' ')[0], line.split(' ')[2], line.split(' ')[-1]
        if left not in identifier or right not in identifier:
            data.append(line)
        else:
            identifier[target] = (identifier[left] | identifier[right]) & 0xFFFF
    elif "LSHIFT" in line:
        left, right, target = line.split(' ')[0], int(line.split(' ')[2]), line.split(' ')[-1]
        if left not in identifier:
            data.append(line)
        else:
            identifier[target] = (identifier[left] << right) & 0xFFFF
    elif "RSHIFT" in line:
        left, right, target = line.split(' ')[0], int(line.split(' ')[2]), line.split(' ')[-1]
        if left not in identifier:
            data.append(line)
        else:
            identifier[target] = (identifier[left] >> right) & 0xFFFF
    elif "NOT" in line:
        inp, target = line.split(' ')[1], line.split(' ')[-1]
        if inp not in identifier:
            data.append(line)
        else:
            identifier[target] = ~identifier[inp] & 0xFFFF
    else:
        left, right = line.split(" ")[0], line.split(" ")[-1]
        if left.isdigit():
            left = int(left)
            identifier[right] = left
        elif left in identifier:
            identifier[right] = identifier[left]
        else:
            data.append(line)

print(identifier["a"])
