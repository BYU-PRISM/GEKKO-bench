# co_wiki_piecewise_linear_slack
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  piecewise linear function with slack variables
# Type:         LP, minimize
# Solver size:  14 variables (0 integer), 6 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    5.5, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Apps/PiecewiseLinear
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/PiecewiseLinear
# piecewise linear function with slacks (LP)
import matplotlib.pyplot as plt
from gekko import GEKKO
import numpy as np

m = GEKKO()
m.options.SOLVER = 1

xz = m.FV(value = 4.5)
yz = m.Var()

xp_val = np.array([1, 2, 3, 3.5,   4, 5])
yp_val = np.array([1, 0, 2, 2.5, 2.8, 3])
xp = [m.Param(value=xp_val[i]) for i in range(6)]
yp = [m.Param(value=yp_val[i]) for i in range(6)]

x = [m.Var(lb=xp[i],ub=xp[i+1]) for i in range(5)]
x[0].lower = -1e20
x[-1].upper = 1e20

# Variables
slk_u = [m.Var(value=1,lb=0) for i in range(4)]
slk_l = [m.Var(value=1,lb=0) for i in range(4)]

# Intermediates
slope = []
for i in range(5):
    slope.append(m.Intermediate((yp[i+1]-yp[i]) / (xp[i+1]-xp[i])))

y = []
for i in range(5):
    y.append(m.Intermediate((x[i]-xp[i])*slope[i]))

for i in range(4):
    m.Obj(slk_u[i] + slk_l[i])

m.Equation(xz == x[0]   + slk_u[0])
for i in range(3):
    m.Equation(xz == x[i+1] + slk_u[i+1] - slk_l[i])
m.Equation(xz == x[4]                - slk_l[3])

m.Equation(yz == yp[0] + y[0] + y[1] + y[2] + y[3] + y[4])

m.solve()

plt.plot(xp,yp,'rx-',label='PWL function')
plt.plot(xz,yz,'bo',label='Data')
plt.show()
