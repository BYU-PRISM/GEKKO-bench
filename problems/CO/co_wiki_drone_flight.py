# co_wiki_drone_flight
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  drone flight path
# Type:         MINLP, minimize
# Solver size:  888 variables (1 integer), 792 equations, 0 slacks
# Time points:  100
# Features:     dynamic optimization; differential equations; nonlinear equations
# Reference:    3000.4627775, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Apps/DroneFlight
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/DroneFlight
# drone minimum time acceleration (OPTCTRL)
from gekko import GEKKO
import matplotlib.pyplot as plt
import numpy as np

m = GEKKO(remote=False)
m.time = np.linspace(0, 1, 100)

# variables
Z1 = m.Var(value=0, ub=330, lb=0)
Z2 = m.Var(value=0, ub=33, lb=0)
m.fix_final(Z2, 0)
m.fix_final(Z1, 300)

# adjust final time
tf = m.FV(value=500, lb=0.1)
tf.STATUS = 1

# discrete decision - manipulated variable
u = m.MV(value=1, lb=-2, ub=1, integer=True)
u.STATUS = 1

m.Equation(Z1.dt() / tf == Z2)
m.Equation(Z2.dt() / tf == u)

m.Minimize(tf)

# options
m.options.IMODE = 6
m.options.SOLVER = 1

m.solve(disp=False)

# display solution
print("Total time: " + str(tf.value[0]))
tm = m.time * tf.value[0]
plt.figure(figsize=(6,4))
plt.subplot(211)
plt.plot(tm, Z1, label=r'$Z_1$')
plt.plot(tm, Z2, label=r'$Z_2$')
plt.ylabel('Z'); plt.legend(); plt.grid()
plt.subplot(212)
plt.plot(tm, u, label=r'$u$')
plt.ylabel('u'); plt.xlabel('Time')
plt.legend(); plt.grid(); plt.tight_layout()
plt.savefig('optimal_time.png',dpi=300); plt.show()
