import sys

def max_v(vals, min_left):
    v = max(vals[:len(vals) - min_left])
    return v, vals[vals.index(v) + 1:]

def joltage(line):
    vals = list(map(int,list(line)))
    voltage = []
    for min_left in range(11, -1, -1):
        v, vals = max_v(vals,min_left)
        voltage.append(v)
    return int(''.join(map(str,voltage)))


def solve(input):
    return sum([joltage(line) for line in input.splitlines()])

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   