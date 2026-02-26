input = [
    [int(id) for id in x.split("-")]
    for x in open("input.txt", "r").readlines()[0].split(",")
]


def is_repeated(id):
    for divisor in range(2, len(str(id)) + 1):
        if not len(str(id)) % divisor:
            if str(id) == str(id)[0 : len(str(id)) // divisor] * divisor:
                return True
    return False


sum = 0
for _range in input:
    for id in range(_range[0], _range[1] + 1):
        if is_repeated(id):
            sum += id

print(sum)
