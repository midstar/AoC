import sys

def solve(input):
    corners = [tuple(map(int,line.split(','))) for line in input.splitlines()]

    # Areas
    areas = []
    corners_left = corners.copy()
    while(corners_left):
        c1,r1 = corners_left.pop()
        for c2, r2 in corners_left:
            area = (abs(c1 - c2)+1)*(abs(r1 - r2)+1)
            areas.append(area)
    return(max(areas))


if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   