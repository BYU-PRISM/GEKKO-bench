# tr_q198
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  renewable and dispatchable power balance
# Type:         LP, minimize
# Solver size:  49 variables (0 integer), 49 equations, 0 slacks
# Time points:  50
# Features:     dynamic optimization; square system
# Reference:    79.51563713, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 198
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
m = GEKKO()
m.time = np.linspace(0,1)
# Non-dispatchable power
solar = m.Param(ub=1.5); wind = m.Param(ub=1.0)
solar.value = np.sin(m.time)+1.0; wind.value = np.cos(m.time)+1.0
total_energy_demand = 4
# Variable for dispatchable power
hydro = m.Var(lb=0,ub=3)
# Total energy demand constraint
m.Equation(solar + wind + hydro == total_energy_demand)
# Objective function (e.g., minimize hydro)
m.Minimize(hydro)
# Solve the optimization problem
m.options.IMODE=6
m.solve()
