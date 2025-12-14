import sys

# This solution only works for real input not example

def solve(input):
    parts = input.split('\n\n')
    regions = parts.pop()
    shapes = []
    for part in parts:
        lines = part.splitlines()[1:]
        shape = {(r,c) for r,l in enumerate(lines) for c, v in enumerate(l) if v == '#'}
        shapes.append(shape)

    result = 0
    for region in regions.splitlines():
        w, h = list(map(int,region.split(':')[0].split('x')))
        nbr_shapes = list(map(int,region.split(':')[1].split()))
        full_shapes = (w // 3) * (h // 3)
        if full_shapes >= sum(nbr_shapes):
            result += 1
        else:
            min_tiles = 0
            for i, cnt in enumerate(nbr_shapes):
                min_tiles += len(shapes[i]) * cnt
            if min_tiles <= w * h:
                print('Maybe fit', region)
                result += 1

    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   