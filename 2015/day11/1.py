inp = "cqjxjnds"

m1 = {char:num for char in "abcdefghijklmnopqrstuvwxyz" for num in range(1, 27)}
m2 = {num:char for num in range(1, 27) for char in "abcdefghijklmnopqrstuvwxyz"}

def plus(s):
    for 