# ex_max_function
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  maximum function, complementarity and integer forms
# Type:         MINLP, minimize
# Solver size:  189 variables (1 integer), 147 equations, 42 slacks
# Features:     steady-state estimation; Gekko objects: min; nonsmooth; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/examples/max_function.py
#
# The rest of the file is the published script, unchanged.
import numpy as np
import matplotlib.pyplot as plt
from gekko import GEKKO
m = GEKKO(remote=False)
p = m.Param(value=np.linspace(10,20,21))
x = m.Var()
m.Equation(x==p)
# with MPCCs
y2 = m.min2(p,15)
# with integer variables
y3 = m.max3(p,16)
m.options.IMODE = 2
m.solve()
plt.plot(p,x,'b-',label='x')
plt.plot(p,y2,'g:',label='MPCC')
plt.plot(p,y3,'r--',label='Integer Switch')
plt.legend()
plt.xlabel('x')
plt.ylabel('y')
plt.show()
