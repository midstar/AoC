import sys

def solve(input):
    id =  {}
    for l in input.splitlines():
        id[int(l)] = id.get(int(l),0) + 1
    sid = sorted(id, key=id.get, reverse=True)

    return sid[0] * sid[1] * sid[2]

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   