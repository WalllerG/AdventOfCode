def memory_length(s):
    s = s[1:-1]
    count = i = 0
    while i < len(s):
        if s[i] == '\\':
            i += 4 if s[i + 1] == 'x' else 2
        else:
            i += 1
        count += 1
    return count

with open('input.txt') as f:
    lines = [line.strip() for line in f if line.strip()]

print(sum(len(line) - memory_length(line) for line in lines))