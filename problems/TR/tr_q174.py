# tr_q174
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  optimal control with terminal constraints
# Type:         QP, minimize
# Solver size:  133 variables (0 integer), 133 equations, 0 slacks
# Time points:  20
# Features:     dynamic optimization; differential equations; square system
# Reference:    19.000027192, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 174
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
m = GEKKO()
m.time = np.linspace(0,10,20)
# Variables
x = m.Var()
u = m.MV(); u.STATUS=1
# Dynamics
m.Equation(x.dt() == u)
# Terminal constraint
p = np.zeros_like(m.time); p[-1] = 1
final = m.Param(p)
m.Equation(final*(x-10) == 0)
# Objective
m.Minimize(u**2)
m.options.IMODE=6
m.solve()
