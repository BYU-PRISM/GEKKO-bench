# ex_optimization_introduction_c06
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  small nonconvex NLP
# Type:         NLP, minimize
# Solver size:  4 variables (0 integer), 2 equations, 2 slacks
# Features:     steady-state optimization; square system
# Reference:    -0.25000012879, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/examples/Optimization_Introduction.ipynb cell 6
#
# The rest of the file is the published script, unchanged.
from scipy.optimize import linprog
from gekko import GEKKO
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize
from gekko import GEKKO    
# solve NLP
m = GEKKO(remote=False)
x,y = m.Array(m.Var,2,lb=1,ub=3)
y.LOWER=2
m.Minimize(x*y**2-x**2-y**2)
m.Equations([x+y>=4,x*y<=5])
m.solve(disp=False)
xopt = x.value[0]; yopt = y.value[0]
print('x:', xopt,'y:', yopt,'obj:',m.options.objfcnval)
