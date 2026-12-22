# ex_optimization_introduction_c02
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  small LP with contour plot
# Type:         LP, minimize
# Solver size:  6 variables (0 integer), 4 equations, 4 slacks
# Features:     steady-state optimization
# Reference:    -4.4999997642, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/Optimization_Introduction.ipynb cell 2
#
# The rest of the file is the published script, unchanged.
from scipy.optimize import linprog
from gekko import GEKKO
# solve LP
m = GEKKO(remote=False)
x,y = m.Array(m.Var,2,lb=0)
m.Equations([6*x+4*y<=24,x+2*y<=6,-x+y<=1,y<=2])
m.Maximize(x+y)
m.solve(disp=False)
xopt = x.value[0]; yopt = y.value[0]
print('x:', xopt,'y:', yopt,'obj:',-m.options.objfcnval)
