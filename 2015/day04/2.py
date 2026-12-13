import hashlib

with open('input.txt') as f:
    secret_key = f.read().strip()

number = 1

print("Mining... this may take a few seconds.")

while True:
    text_to_hash = f"{secret_key}{number}"
    result = hashlib.md5(text_to_hash.encode()).hexdigest()
    if result.startswith('000000'):
        print(number)
        break
        
    number += 1