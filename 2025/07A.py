import sys

def traverse(grid, start):
    q = [start]
    visited = set()
    nbr_split = 0
    while q:
        pos = q.pop(0)
        if pos in visited: continue
        visited.add(pos)
        if grid[pos] == '^':
            for p in {(pos[0], pos[1] + dc) for dc in [-1, 1]}:
                if p in grid: q.append(p)
            nbr_split += 1
        else:
            p = (pos[0] + 1, pos[1])
            if p in grid:
                q.append(p)
    return nbr_split

def solve(input):
    grid = {(r,c) : v for r,l in enumerate(input.splitlines()) for c, v in enumerate(l)}
    start = [p for p, v in grid.items() if v == 'S'][0]
    return traverse(grid, start)

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   