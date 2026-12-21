import sys

P = {c:i for i, c in enumerate('roygbv')}

def dist(src,dst):
    s = P[src]
    d = P[dst]
    if d > s:
        return d - s
    return (len(P) - s) + d

def pop_largest(src,input):
    largest = ['r', 0,0]
    for i, dst in enumerate(input):
        l = dist(src,dst)
        if l == len(P):
            largest = [dst,l,i]
            break
        if largest[1] < l:
            largest = [dst,l,i]
    return largest[0], largest[1], input[:largest[2]] + input[largest[2] + 1:]

def solve(input):
    result = 0
    src = 'r'
    input = input[:-1]
    while len(input) > 0:
        src, l, input = pop_largest(src,input)
        result += l

    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   