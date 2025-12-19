import sys
import z3

'''
    This is a linear equation. For example:
    # (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}

    Button 4 + 5 presses = 3
    Button 1 + 5 presses = 5
    Button 2 + 3 + 4 presses = 4
    Button 0 + 1 + 3 presses = 7


    Use z library to solve the equation, nbr presses for each button 

'''

def solve(input):
    result = 0
    for line in input.splitlines():
        buttons = [tuple(map(int,part[1:-1].split(','))) for part in line.split(']')[1].split('{')[0].split()]
        joltages = list(map(int,line.split('{')[1][:-1].split(',')))
        solver = z3.Optimize()
        presses = z3.IntVector('presses',len(buttons))
        for i,_ in enumerate(presses):
            solver.add(presses[i] >= 0)
        for i, joltage in enumerate(joltages):
            solver.add(sum(presses[j] for j,btn in enumerate(buttons) if i in btn) == joltage)
        zpresses = z3.Sum(presses)
        solver.minimize(zpresses)
        solver.check()
        result += solver.model().eval(zpresses).as_long()
    return result

if __name__ == '__main__':
    print(solve(open(sys.argv[1]).read()))   