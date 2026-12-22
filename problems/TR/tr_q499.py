# tr_q499
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  differential equation simulation
# Type:         LP, minimize
# Solver size:  98 variables (0 integer), 98 equations, 0 slacks
# Time points:  50
# Features:     dynamic simulation; differential equations; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 499
#
# The rest of the file is the published script, unchanged.
import numpy as np
from gekko import GEKKO
m = GEKKO()    # create GEKKO model
k = 0.3        # constant
y = m.Var(5.0) # create GEKKO variable
m.Equation(y.dt()==-k*y) # create GEKKO equation
m.time = np.linspace(0,20) # time points
# solve ODE
m.options.IMODE = 4
m.solve(disp=False)
