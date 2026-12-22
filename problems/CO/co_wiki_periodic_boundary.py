# co_wiki_periodic_boundary
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  periodic boundary condition
# Type:         NLP, minimize
# Solver size:  560 variables (0 integer), 482 equations, 0 slacks
# Time points:  81
# Features:     dynamic optimization; differential equations; Gekko objects: periodic
# Reference:    33.713561657, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Apps/PeriodicBoundaryConditions
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/PeriodicBoundaryConditions
# periodic boundary condition control (OPTCTRL)
from gekko import GEKKO
import numpy as np
m = GEKKO()
m.time = np.linspace(0,8,81)
t = m.Param(m.time)
u = m.MV(1,lb=0,ub=5); u.STATUS=1
x = m.Var(1)
m.periodic(u)
m.periodic(x)
m.Minimize((x-3)**2)
m.Equation(x.dt()+x==m.cos(t)+u)
m.options.IMODE = 6
m.solve()

import matplotlib.pyplot as plt
plt.plot(m.time,u,m.time,x)
plt.legend(['u','x'])
plt.show()
