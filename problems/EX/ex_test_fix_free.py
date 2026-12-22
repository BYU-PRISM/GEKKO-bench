# ex_test_fix_free
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  fixing and freeing variables at time points
# Type:         QP, minimize
# Solver size:  30 variables (0 integer), 20 equations, 0 slacks
# Time points:  11
# Features:     dynamic optimization; differential equations
# Reference:    5.3159996541, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_fix_free.py
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
import matplotlib.pyplot as plt

m = GEKKO(remote=False)

t = np.linspace(0,10,11)
m.time = t

p = m.Param(t+1,lb=0.2,ub=1)
x = m.Var(0)

m.Equation(x.dt()==p)
m.Minimize(x**2)
m.options.IMODE = 6

m.free(p)
m.fix_initial(p,0.9)
m.fix_final(p,1.0)
m.free_initial(x)
#m.free_final(x)
m.solve(disp=True)

plt.plot(t,p.value,'ro-')
plt.plot(t,x.value,'bx-')
plt.show()
