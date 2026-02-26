input = [x.strip() for x in open("input.txt", "r").readlines()]

cursor = 50
counter = 0

for direction in input:
    multiplier = int(direction[0] == "R") * 2 - 1
    cursor += multiplier * int(direction[1:])
    if cursor % 100 == 0:
        counter += 1

print(counter)
