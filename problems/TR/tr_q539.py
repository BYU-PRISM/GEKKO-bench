# tr_q539
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  differential equation simulation
# Type:         LP, minimize
# Solver size:  98 variables (0 integer), 98 equations, 0 slacks
# Time points:  50
# Features:     dynamic simulation; differential equations; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 539
#
# The rest of the file is the published script, unchanged.
import numpy as np
from gekko import GEKKO
m = GEKKO(remote=False)
m.time = np.linspace(0,5)
x = m.Var(0)
m.Equation(x.dt()+x==12)
m.options.IMODE=4
m.solve(disp=False)

import matplotlib.pyplot as plt
plt.plot(m.time,x)
plt.show()
