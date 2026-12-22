# ex_optimization_introduction_c08
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  small MILP with contour plot
# Type:         MILP, minimize
# Solver size:  6 variables (2 integer), 4 equations, 4 slacks
# Features:     steady-state optimization
# Reference:    -4.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/examples/Optimization_Introduction.ipynb cell 8
#
# The rest of the file is the published script, unchanged.
from scipy.optimize import linprog
from gekko import GEKKO
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize
from gekko import GEKKO    
# solve MILP
m = GEKKO(remote=False)
x,y = m.Array(m.Var,2,lb=0,integer=True)
m.Equations([6*x+4*y<=24,x+2*y<=6,-x+y<=1,y<=2])
m.Maximize(x+y)
m.options.SOLVER=1
m.solve(disp=False)
xopt = x.value[0]; yopt = y.value[0]
print('x:', xopt,'y:', yopt,'obj:',-m.options.objfcnval)
