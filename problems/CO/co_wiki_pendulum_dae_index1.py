# co_wiki_pendulum_dae_index1
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  pendulum, index-1 differential-algebraic equations
# Type:         NLP, minimize
# Solver size:  1,782 variables (0 integer), 1,782 equations, 0 slacks
# Time points:  100
# Features:     dynamic simulation; differential equations; no objective; nonlinear equations; square system
# Reference:    0.0, local (the published script with APOPT, last solve)
# Checked:      one solver finished
# Source:       https://apmonitor.com/wiki/index.php/Apps/PendulumMotion
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/PendulumMotion
# pendulum index-1 DAE simulation (SIM)
# Pendulum - Index 1 DAE
from gekko import GEKKO
import numpy as np

mass = 1
g = 9.81
s = 1

m = GEKKO()
x = m.Var(0)
y = m.Var(-s)
v = m.Var(1)
w = m.Var(0)
lam = m.Var(mass*(1+s*g)/2*s**2)

m.Equation(mass*(v**2+w**2-g*y)-2*lam*(x**2+y**2)==0)
m.Equation(x.dt()==v)
m.Equation(y.dt()==w)
m.Equation(mass*v.dt()==-2*x*lam)
m.Equation(mass*w.dt()==-mass*g - 2*y*lam)

m.time = np.linspace(0,2*np.pi,100)
m.options.IMODE=4
m.options.NODES=3
m.solve(disp=False)

import matplotlib.pyplot as plt
plt.figure(figsize=(10,5))
plt.subplot(3,1,1)
plt.plot(m.time,x.value,label='x')
plt.plot(m.time,y.value,label='y')
plt.ylabel('Position')
plt.legend(); plt.grid()
plt.subplot(3,1,2)
plt.plot(m.time,v.value,label='v')
plt.plot(m.time,w.value,label='w')
plt.ylabel('Velocity')
plt.legend(); plt.grid()
plt.subplot(3,1,3)
plt.plot(m.time,lam.value,label=r'$\lambda$')
plt.legend(); plt.grid()
plt.xlabel('Time')
plt.savefig('index1.png',dpi=600)
plt.show()
