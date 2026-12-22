# tr_q208
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  power generation portfolio
# Type:         LP, minimize
# Solver size:  3,100 variables (0 integer), 3,000 equations, 0 slacks
# Time points:  101
# Features:     dynamic optimization; differential equations; L1-norm objective
# Reference:    356.2646063, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 208
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
t = np.linspace(0,1,101)
m = GEKKO(remote=False); m.time=t
d1  = m.Param(np.cos(2*np.pi*t)+3)
d2  = m.Param(1.5*np.sin(2*np.pi*t)+7)
g1  = m.Var(d1[0]); g2 = m.Intermediate(g1*2)
J1  = m.CV(0); J1.STATUS=1; J1.SPHI=J1.SPLO=0; J1.WSPHI=1000; J1.WSPLO=1
J2  = m.CV(0); J2.STATUS=1; J2.SPHI=J2.SPLO=0; J2.WSPHI=1000; J2.WSPLO=1
r = m.MV(0,lb=-1,ub=1); r.STATUS=1
m.Equations([g1.dt()==r, J1==d1-g1, J2==d2-g2])
m.options.IMODE=6; m.solve()
