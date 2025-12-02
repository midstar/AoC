import sys

def has_pattern(v):
    v_s = str(v)
    if len(v_s) % 2 == 0:
        first, second = v_s[:len(v_s)//2], v_s[len(v_s)//2:]
        if first == second: return True
    return False

def invalids(minv, maxv):
    result = 0
    for v in range(minv,maxv+1):
        if has_pattern(v): result += v
    return result

def solve(input):
    return sum([invalids(*tuple(map(int,line.split('-')))) for line in input.split(',')])

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   