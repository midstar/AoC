import sys

def solve(input):
    lines = [tuple(l.split()) for l in input.replace('-',' ').replace(':','').splitlines()]
    return sum([int(minc) <= code.count(c) <= int(maxc) for minc, maxc, c, code in lines])

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   