import sys

def solve(input):
    instructions = [(-1 if line[0] == 'L' else 1) * int(line[1:]) for line in input.splitlines()]

    result = 0
    current = 50
    for steps in instructions:
        prev_current = current
        result += int(abs(steps) / 100) # Full wraps
        current = (current + steps) % 100
        if prev_current != 0 and current != 0:
            if (steps < 0 and current > prev_current) or \
                steps > 0 and current < prev_current: 
                result += 1 # Wrap
        if current == 0: result += 1

    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   