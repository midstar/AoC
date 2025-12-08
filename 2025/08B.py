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
        if len(cirquits) == 1 and len(cirquits[0]) == len(nodes):
            return node1[0] * node2[0]

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   