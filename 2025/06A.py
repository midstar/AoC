import sys, math

def solve(input):
    lines = input.splitlines()
    operators = lines.pop().split()
    numbers = [list(map(int,line.split())) for line in lines]
    result = 0
    for i, op in enumerate(operators):
        n = [nrow[i] for nrow in numbers]
        if op == '+':
            result += sum(n)
        else:
            result += math.prod(n)
    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   