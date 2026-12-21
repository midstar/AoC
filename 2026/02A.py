import sys

P = {c:i for i, c in enumerate('roygbv')}

def dist(src,dst):
    s = P[src]
    d = P[dst]
    if d > s:
        return d - s
    return (len(P) - s) + d

def solve(input):
    result = 0
    src = 'r'
    for dst in input[:-1]:
        result += dist(src,dst)
        src = dst

    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   