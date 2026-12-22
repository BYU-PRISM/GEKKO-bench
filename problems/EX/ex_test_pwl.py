# ex_test_pwl
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  piecewise linear function
# Type:         NLP, minimize
# Solver size:  14 variables (0 integer), 6 equations, 0 slacks
# Features:     steady-state optimization; Gekko objects: pwl; nonsmooth; no objective
# Reference:    5.5, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_pwl.py
#
# The rest of the file is the published script, unchanged.
import matplotlib.pyplot as plt
from gekko import GEKKO
import numpy as np

m = GEKKO(remote=False)
m.options.SOLVER = 1

x = m.FV(value = 4.5)
y = m.Var()

xp = np.array([1, 2, 3, 3.5,   4, 5])
yp = np.array([1, 0, 2, 2.5, 2.8, 3])

m.pwl(x,y,xp,yp)

m.solve()

plt.plot(xp,yp,'rx-',label='PWL function')
plt.plot(x,y,'bo',label='Data')
plt.show()
