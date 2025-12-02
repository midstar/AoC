import sys

def is_repeated(s, pattern):
    s_l = len(s) 
    p_l = len(pattern)
    if s_l % p_l != 0: return False
    for i in range(1,s_l // p_l):
        if s[i*p_l:i*p_l + p_l] != pattern: return False
    return True

def has_pattern(v):
    v_s = str(v)
    for i in range(1, (len(v_s) // 2) + 1):
        if is_repeated(v_s, v_s[:i]): return True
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
