import sys

def solve(input):
    instructions = [(line[0],int(line[1:])) for line in input.splitlines()]

    current = 50
    result = 0
    sign = { 'L' : -1, 'R' : 1}
    for (dir, steps) in instructions:
        current += sign[dir] * (steps % 100)
        if current < 0:
            current = 100 + current
        if current > 99:
            current = current - 100
        if current == 0:
            result += 1

    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   