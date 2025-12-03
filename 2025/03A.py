import sys

def joltage(line):
    vals = list(map(int,list(line)))
    v_1 = max(vals[:len(vals) - 1])
    v_1i = vals.index(v_1)
    v_2 = max(vals[v_1i + 1:])
    return v_1 * 10 + v_2


def solve(input):
    return sum([joltage(line) for line in input.splitlines()])

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   