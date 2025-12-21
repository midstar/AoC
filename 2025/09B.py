import sys, math

def pop_closest(corner, corners):
    x, y = corner
    suggestions = []
    for x2, y2 in corners:
        if x == x2 or y == y2:
            dist = math.sqrt((x -x2)**2 + (y-y2)**2)
            suggestions.append((dist,x2,y2))
    suggestions.sort()
    if len(suggestions) == 0:
        return None
    closest = (suggestions[0][1],suggestions[0][2])
    corners.remove(closest)
    return closest

def identify_border(corners):
    # Identify border
    border_lines = set()
    corners_set = set(corners.copy())
    corner = corners_set.pop()
    first_corner = corner
    while(corners_set):
        corney2 = pop_closest(corner,corners_set)
        border_lines.add((corner,corney2))
        corner = corney2
    border_lines.add((corner,first_corner))
    return border_lines

def is_valid(corner1, corner2, corners, border_lines):
    # Check for corners inside
    x1, y1 = corner1
    x2, y2 = corner2
    xmin = min(x1,x2)
    xmax = max(x1,x2)
    ymin = min(y1,y2)
    ymax = max(y1,y2)
    for x,y in corners:
        if x > xmin and x < xmax:
            if y > ymin and y < ymax:
                return False
    
    # Check for borders crossing
    for (x1,y1),(x2,y2) in border_lines:      
        xlmin = min(x1,x2)
        xlmax = max(x1,x2)
        ylmin = min(y1,y2)
        ylmax = max(y1,y2)
        if x1 == x2 and x1 > xmin and x1 < xmax:
            # Vertical line
            if ylmin <= ymin and ylmax >= ymax:
                return False
        if y1 == y2 and y1 > ymin and y1 < ymax:
            # Horizontal line
            if xlmin <= xmin and xlmax >= xmax:
                return False
        
    return True

def solve(input):
    corners = [tuple(map(int,line.split(','))) for line in input.splitlines()]

    border_lines = identify_border(corners)

    # Areas
    areas = []
    corners_left = corners.copy()
    while(corners_left):
        x1,y1 = corners_left.pop()
        for x2, y2 in corners_left:
            if is_valid((x1,y1),(x2,y2),corners,border_lines):
                areas.append((abs(x1 - x2)+1)*(abs(y1 - y2)+1))
    return(max(areas))


if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   