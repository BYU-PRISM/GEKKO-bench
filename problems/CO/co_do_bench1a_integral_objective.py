# co_do_bench1a_integral_objective
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  optimal control with an integral objective
# Type:         NLP, minimize
# Solver size:  500 variables (0 integer), 400 equations, 0 slacks
# Time points:  101
# Features:     dynamic optimization; differential equations; quadratic constraints
# Reference:    0.75869384511, local (the published script with its own solver choice, last solve)
# Checked:      one solver finished
# Source:       https://apmonitor.com/do/index.php/Main/DynamicOptimizationBenchmarks
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/do/index.php/Main/DynamicOptimizationBenchmarks
# benchmark 1a nonlinear integral objective (OPTCTRL)
import numpy as np
import matplotlib.pyplot as plt
from gekko import GEKKO

m = GEKKO()

nt = 101
m.time = np.linspace(0,1,nt)

# Variables
x1 = m.Var(value=1)
x2 = m.Var(value=0)
u = m.Var(value=-0.75)

p = np.zeros(nt)
p[-1] = 1.0
final = m.Param(value=p)

# Equations
m.Equation(x1.dt()==u)
m.Equation(x2.dt()==x1**2 + u**2)

# Objective Function
m.Obj(x2*final)

m.options.IMODE = 6
m.solve()

plt.figure(1)
plt.plot(m.time,x1.value,'k:',lw=2,label=r'$x_1$')
plt.plot(m.time,x2.value,'b-',lw=2,label=r'$x_2$')
plt.plot(m.time,u.value,'r--',lw=2,label=r'$u$')
plt.legend(loc='best')
plt.xlabel('Time')
plt.ylabel('Value')
plt.show()
