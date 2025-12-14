import sys

cache = {}
def nbr_paths(devices,device,end_device,not_allowed,clear_cache = True):
    global cache
    if clear_cache: cache = {}
    if device in cache:
        return cache[device]
    if device == end_device:
        return 1
    if device == 'out' or device in not_allowed:
        return 0
    result = sum([nbr_paths(devices,d,end_device,not_allowed,False) for d in devices[device]])
    cache[device] = result
    return result

def solve(input):
    devices = {l.split(':')[0] : l.split(':')[1].split() for l in input.splitlines()}
    result = 0

    # svr - fft - dac - out
    a = nbr_paths(devices,'svr','fft',('dac'))
    b = nbr_paths(devices,'fft','dac',('svr'))
    c = nbr_paths(devices,'dac','out',('svr','fft'))
    result += a*b*c

    # svr - dac - fft - out
    a = nbr_paths(devices,'svr','dac',('fft'))
    b = nbr_paths(devices,'dac','fft',('svr'))
    c = nbr_paths(devices,'fft','out',('svr','dac'))
    result += a*b*c
    
    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   