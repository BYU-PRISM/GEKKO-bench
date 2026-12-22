# ex_optimization_introduction_c04
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  small QP with contour plot
# Type:         QP, minimize
# Solver size:  6 variables (0 integer), 4 equations, 4 slacks
# Features:     steady-state optimization
# Reference:    -4.4999996557, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/examples/Optimization_Introduction.ipynb cell 4
#
# The rest of the file is the published script, unchanged.
from scipy.optimize import linprog
from gekko import GEKKO
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize
# solve QP
m = GEKKO(remote=False)
x,y = m.Array(m.Var,2,lb=0)
m.Equations([6*x+4*y<=24,x+2*y<=6,-x+y<=1,y<=2])
m.Maximize(0.5*(x**2+y**2)-2*x+2*y)
m.solve(disp=False)
xopt = x.value[0]; yopt = y.value[0]
print('x:', xopt,'y:', yopt,'obj:',-m.options.objfcnval)
