import sys

def solve(input):
    corners = [tuple(map(int,line.split(','))) for line in input.splitlines()]

    # Areas
    areas = []
    corners_left = corners.copy()
    while(corners_left):
        x1,y1 = corners_left.pop()
        for x2, y2 in corners_left:
            areas.append((abs(x1 - x2)+1)*(abs(y1 - y2)+1))
    return(max(areas))

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   