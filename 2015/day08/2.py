with open('input.txt') as f:
    lines = [line.strip() for line in f if line.strip()]

print(sum(2 + line.count('"') + line.count('\\') for line in lines))