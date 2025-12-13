import sys

def nbr_paths(devices,device,end_device):
    if device == end_device:
        return 1
    return sum([nbr_paths(devices,d,end_device) for d in devices[device]])

def solve(input):
    devices = {l.split(':')[0] : l.split(':')[1].split() for l in input.splitlines()}
    return nbr_paths(devices,'you','out')

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   