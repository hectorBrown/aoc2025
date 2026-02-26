input = [
    [int(id) for id in x.split("-")]
    for x in open("input.txt", "r").readlines()[0].split(",")
]


def is_repeated(id):
    if len(str(id)) % 2:
        return False
    return str(id)[0 : len(str(id)) // 2] == str(id)[len(str(id)) // 2 :]


sum = 0
for _range in input:
    for id in range(_range[0], _range[1] + 1):
        if is_repeated(id):
            sum += id

print(sum)
