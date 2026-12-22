# co_do_bench5_catalyst_mixing
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  catalyst mixing profile
# Type:         NLP, minimize
# Solver size:  900 variables (0 integer), 800 equations, 0 slacks
# Time points:  101
# Features:     dynamic optimization; differential equations; quadratic constraints
# Reference:    -0.47480168946, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/do/index.php/Main/DynamicOptimizationBenchmarks
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/do/index.php/Main/DynamicOptimizationBenchmarks
# benchmark 5 catalyst mixing bang-bang control (OPTCTRL)
import numpy as np
import matplotlib.pyplot as plt
from gekko import GEKKO

m = GEKKO()

nt = 101
m.time = np.linspace(0,12,nt)

# Parameters
u = m.MV(value=1,ub=1,lb=0)
u.STATUS = 1
u.DCOST = 0

# Variables
x1 = m.Var(value=1)
x2 = m.Var(value=0)

p = np.zeros(nt)
p[-1] = 1.0
final = m.Param(value=p)

# Equations
m.Equation(x1.dt()==u*(10*x2-x1))
m.Equation(x2.dt()==-u*(10*x2-x1)-(1-u)*x2)

# Objective Function
m.Obj(-final*(1-x1-x2))

m.options.IMODE = 6
m.solve()

print('Objective: ' + str(1-x1[-1]-x2[-1]))

plt.figure(1)

plt.subplot(2,1,1)
plt.plot(m.time,x1.value,'k:',lw=2,label=r'$x_1$')
plt.plot(m.time,x2.value,'b-',lw=2,label=r'$x_2$')
plt.ylabel('Value')
plt.legend(loc='best')

plt.subplot(2,1,2)
plt.plot(m.time,u.value,'r-',lw=2,label=r'$u$')
plt.legend(loc='best')
plt.xlabel('Time')
plt.ylabel('Value')

plt.show()
