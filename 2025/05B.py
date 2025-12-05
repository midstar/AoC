import sys

def in_range(range1, range2):
    if (range1[0] >= range2[0] and range1[0] <= range2[1]) or \
       (range1[1] >= range2[0] and range1[1] <= range2[1]) or \
       (range1[0] <= range2[0] and range1[1] >= range2[1]):
        return True
    return False

def solve(input):
    ranges = [list(map(int,l.split('-'))) for l in input.split('\n\n')[0].splitlines()]
    unique_ranges = []
    while ranges:
        range = ranges.pop(0)
        for range2 in ranges:
            if in_range(range, range2):
                range2[0] = min(range[0] ,range2[0])
                range2[1] = max(range[1] ,range2[1])
                range = None
                break
        if range:
            unique_ranges.append(range)

    return sum([1 + r[1] - r[0] for r in unique_ranges])

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   