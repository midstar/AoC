import sys

def press(indicators, button):
    l = list(indicators)
    for i in button:
        if l[i] == '.': l[i] = '#'
        else: l[i] = '.'
    return ''.join(l)



cache = {}
def nbr_presses(buttons, target, indicators, button,level = 0):
    key = (indicators,button)
    if key in cache:
        return cache[key]
    else:
        cache[key] = -1 # Unknown
    indicators = press(indicators,button)
    result = 0
    if indicators != target:
        result = 10000000
        for button2 in buttons:
            r = nbr_presses(buttons,target, indicators,button2, level+1)
            if r != -1:
                result = min(result,r)
    result += 1
    cache[key] = result
    return result    

def solve(input):
    sys.setrecursionlimit(10**6)
    result = 0
    for line in input.splitlines():
        target = line.split(']')[0][1:]
        buttons = {tuple(map(int,part[1:-1].split(','))) for part in line.split(']')[1].split('{')[0].split()}
        lineresult = 10000000
        global cache
        cache = {} # Clear
        for button in buttons:
            lineresult = min(lineresult,nbr_presses(buttons,target, '.' * len(target),button))
        result += lineresult
    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   