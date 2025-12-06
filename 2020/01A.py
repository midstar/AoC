import sys

def solve(input):
    numbers = [int(line)for line in input.splitlines()]
    for number in numbers:
        v = 2020 - number
        if v in numbers:
            return number * v

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   