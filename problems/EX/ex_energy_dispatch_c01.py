# ex_energy_dispatch_c01
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  energy load following with ramp limits
# Type:         LP, minimize
# Solver size:  1,900 variables (0 integer), 1,800 equations, 0 slacks
# Time points:  101
# Features:     dynamic optimization; differential equations; L1-norm objective
# Reference:    76.206788841, local (the published script with its own solver choice, last solve)
# Checked:      one solver finished
# Source:       gekko/examples/Energy_Dispatch.ipynb cell 1
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0,1,101)
m = GEKKO(remote=False); m.time=t

d = m.Param(np.cos(2*np.pi*t)+3)
g = m.Var(d[0])
J  = m.CV(0)
J.STATUS=1; J.SPHI=J.SPLO=0
J.WSPHI=1000; J.WSPLO=1
r = m.MV(0,lb=-1,ub=1); r.STATUS=1
m.Equations([g.dt()==r, J==d-g])
m.options.IMODE=6; m.solve(disp=False)

plt.plot(t,g,'b:',label='Production')
plt.plot(t,d,'r-',label='Demand')
plt.plot(t,r,'k--',label='Ramp Rate')
plt.legend(); plt.grid(); plt.show()
