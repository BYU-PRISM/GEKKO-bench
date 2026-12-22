# co_wiki_integer_program
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small integer program
# Type:         MILP, minimize
# Solver size:  5 variables (2 integer), 3 equations, 3 slacks
# Features:     steady-state optimization
# Reference:    -2.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/wiki/index.php/Main/IntegerProgramming
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Main/IntegerProgramming
# two variable integer linear program (MILP)
from gekko import GEKKO
m = GEKKO()
x,y = m.Array(m.Var,2,integer=True,lb=0) 
m.Maximize(y)
m.Equations([-x+y<=1,
             3*x+2*y<=12,
             2*x+3*y<=12])
m.options.SOLVER = 1
m.solve()
print('Objective: ', -m.options.OBJFCNVAL)
print('x: ', x.value[0])
print('y: ', y.value[0])
