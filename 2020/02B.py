import sys

def solve(input):
    lines = [tuple(l.split()) for l in input.replace('-',' ').replace(':','').splitlines()]
    result = 0
    for minc, maxc, c, code in lines:
        if (code[int(minc) - 1] == c) != (code[int(maxc) - 1] == c):
            result += 1
    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   