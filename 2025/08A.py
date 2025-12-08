import sys, math

def get_cirquit(cirquits, node):
    for i, nodes in enumerate(cirquits):
        if node in nodes:
            return i
    return -1 # Not found

def solve(input):
    nodes = [tuple(map(int,line.split(','))) for line in input.splitlines()]

    # Calculate distances
    dists = []
    nodes_left = nodes.copy()
    while(nodes_left):
        node = nodes_left.pop()
        for node2 in nodes_left:
            dist = math.sqrt((node[0]-node2[0])**2 + (node[1]-node2[1])**2 + (node[2]-node2[2])**2)
            dists.append((dist,node,node2))
    dists.sort()
    dists = dists[:1000] # Use 10 for example and 1000 for real

    # Cirquits
    cirquits = []
    for _, node1, node2 in dists:
        c1 = get_cirquit(cirquits, node1)
        c2 = get_cirquit(cirquits, node2)
        if c1 == -1 and c2 == -1:
            cirquits.append({node1, node2})
        elif c1 == -1:
            cirquits[c2].add(node1)
        elif c2 == -1:
            cirquits[c1].add(node2)
        elif c1 != c2:
            # Connect two cirquits
            cirquits[c1] = cirquits[c1] | cirquits[c2]
            del cirquits[c2]
    # Add single box junction boxes
    for node in nodes:
        if get_cirquit(cirquits, node) == -1:
            cirquits.append({node})

    # Cirquit sizes
    return math.prod(sorted([len(cirquit) for cirquit in cirquits],reverse=True)[:3])

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   