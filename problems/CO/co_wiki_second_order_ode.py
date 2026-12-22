# co_wiki_second_order_ode
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  second-order differential equation
# Type:         NLP, minimize
# Solver size:  480 variables (0 integer), 480 equations, 0 slacks
# Time points:  41
# Features:     dynamic simulation; differential equations; quadratic constraints; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Apps/2ndOrderDifferential
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/2ndOrderDifferential
# second-order ODE simulation (SIM)
import numpy as np
from gekko import GEKKO
import matplotlib.pyplot as plt
m = GEKKO(remote=False)
m.time = np.arange(0,2.01,0.05)
K = 30
y = m.Var(2.0) 
z = m.Var(-1.0)
t = m.Var(0.0) 
m.Equation(t.dt()==1) 
m.Equation(y.dt()==z)
m.Equation(z.dt()+(0.9+0.7*t)*z+K*y==0)
m.options.IMODE = 4; m.options.NODES = 3
m.solve(disp=False)
plt.plot(m.time,y.value,'r-',label='y')
plt.plot(m.time,z.value,'b--',label='z')
plt.legend()
plt.xlabel('Time')
plt.show()
