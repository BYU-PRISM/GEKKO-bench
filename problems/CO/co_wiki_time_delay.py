# co_wiki_time_delay
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  time delay
# Type:         LP, minimize
# Solver size:  32 variables (0 integer), 32 equations, 0 slacks
# Time points:  9
# Features:     dynamic simulation; Gekko objects: arx; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Apps/TimeDelay
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/TimeDelay
# time delay dead-time simulation (SIM)
import numpy as np
from gekko import GEKKO
import matplotlib.pyplot as plt

# Create GEKKO model
m = GEKKO()

cv = m.Var()
mv = m.Param()

m.delay(mv,cv,4)

m.time = np.linspace(0,120,9)
mv.value = np.zeros(9)
mv.value[3:9] = 1
m.options.imode = 4
m.options.nodes = 2

m.solve() # (GUI=True)

# also create a Python plot
import matplotlib.pyplot as plt

plt.subplot(2,1,1)
plt.plot(m.time,mv.value,'r-',label=r'MV')
plt.legend()
plt.subplot(2,1,2)
plt.plot(m.time,cv.value,'b--',label=r'$CV$')
plt.legend()
plt.show()
