# tr_q222
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  differential equation simulation
# Type:         LP, minimize
# Solver size:  198 variables (0 integer), 198 equations, 0 slacks
# Time points:  100
# Features:     dynamic simulation; differential equations; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 222
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
m = GEKKO()
k = 10
m.time = np.linspace(0,20,100)
y = m.Var(value=5)
t = m.Param(value=m.time)
m.Equation(k*y.dt()==-t*y)
m.options.IMODE=4
m.solve(disp=False)
