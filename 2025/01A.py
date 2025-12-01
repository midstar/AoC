import sys

def solve(input):
    instructions = [(-1 if line[0] == 'L' else 1) * int(line[1:]) for line in input.splitlines()]

    result = 0
    current = 50
    for steps in instructions:
        current = (current + steps) % 100
        if current == 0: result += 1

    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   