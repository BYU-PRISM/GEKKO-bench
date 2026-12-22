# ex_gekko_18examples_c04
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  differential equation simulation
# Type:         LP, minimize
# Solver size:  198 variables (0 integer), 198 equations, 0 slacks
# Time points:  100
# Features:     dynamic simulation; differential equations; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/gekko_18examples.ipynb cell 4
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
import matplotlib.pyplot as plt

m = GEKKO()
m.time = np.linspace(0,20,100)
k = 10
y = m.Var(value=5.0)
t = m.Param(value=m.time)
m.Equation(k*y.dt()==-t*y)
m.options.IMODE = 4
m.solve(disp=False)

plt.plot(m.time,y.value)
plt.xlabel('time')
plt.ylabel('y')
