import sys

cache = {}
def nbr_paths(grid, pos):
    if pos in cache:
        return cache[pos]
    result = 0
    if grid[pos] == '^':
        for p in {(pos[0], pos[1] + dc) for dc in [-1, 1]}:
            if p in grid: 
                result += nbr_paths(grid,p)
    else:
        p = (pos[0] + 1, pos[1])
        if p in grid:
            result += nbr_paths(grid,p)
        else:
            result = 1
    cache[pos] = result
    return result     

def solve(input):
    grid = {(r,c) : v for r,l in enumerate(input.splitlines()) for c, v in enumerate(l)}
    start = [p for p, v in grid.items() if v == 'S'][0]
    return nbr_paths(grid, start)

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   