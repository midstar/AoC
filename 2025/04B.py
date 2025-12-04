import sys

def neighbours_diag(grid,pos):
    n = {(pos[0] + dr, pos[1] + dc) for dr, dc in [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]}
    return {p for p in n if p in grid}

def solve(input):
    grid = {(r,c) for r,l in enumerate(input.splitlines()) for c, v in enumerate(l) if v == '@'}
    len_orig = len(grid)
    last_size = len(grid) + 1 
    while len(grid) != last_size:
        last_size = len(grid)
        grid = grid - {stone for stone in grid if len(neighbours_diag(grid,stone)) < 4}
    return len_orig - len(grid)

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   