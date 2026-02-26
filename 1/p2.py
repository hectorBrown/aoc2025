input = [x.strip() for x in open("input.txt", "r").readlines()]

cursor = 50
counter = 0

# for direction in input:
#     multiplier = int(direction[0] == "R") * 2 - 1
#     turnsize = int(direction[1:])
#     prev_cursor = cursor
#     cursor += multiplier * (turnsize % 100)
#
#     counter += turnsize // 100
#     print(f"{cursor % 100}: {counter}")

for direction in input:
    multiplier = int(direction[0] == "R") * 2 - 1
    for i in range(int(direction[1:])):
        cursor += multiplier
        if cursor % 100 == 0:
            counter += 1
print(counter)
