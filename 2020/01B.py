import sys

def solve(input):
    numbers = [int(line)for line in input.splitlines()]
    for number in numbers:
        v = 2020 - number
        for number2 in numbers:
            v2 = v - number2
            if v2 in numbers:
                return number * number2 * v2

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   