import sys, math

def solve(input):
    lines = input.splitlines()
    operators = lines.pop().split()
    all_numbers = []
    numbers = [] 
    for c in range(len(lines[0])):
        colnum_s = ''
        for r in range(len(lines)):
            colnum_s += lines[r][c]
        if colnum_s.strip() != '':
            numbers.append(int(colnum_s))
        else:
            all_numbers.append(numbers)
            numbers = []
    all_numbers.append(numbers)

    result = 0
    for op in operators:
        n = all_numbers.pop(0)
        if op == '+':
            result += sum(n)
        else:
            result += math.prod(n)
    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   