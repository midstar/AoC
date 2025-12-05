import sys

def in_range(ranges,value):
    for (minv, maxv) in ranges:
        if value >= minv and value <= maxv:
            return True
    return False

def solve(input):
    p1, p2 = tuple(input.split('\n\n'))
    ranges = [tuple(map(int,l.split('-'))) for l in p1.splitlines()]
    return sum(in_range(ranges,int(v)) for v in p2.splitlines())

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   