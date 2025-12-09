import sys, math

def solve(input):
    corners = [tuple(map(int,line.split(','))) for line in input.splitlines()]

    # Areas
    areas = []
    corners_left = corners.copy()
    while(corners_left):
        corner = corners_left.pop()
        for corner2 in corners_left:
            area = (abs(corner[0] - corner2[0])+1)*(abs(corner[1] - corner2[1])+1)
            areas.append(area)
    return(max(areas))


if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   