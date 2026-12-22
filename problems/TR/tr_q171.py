# tr_q171
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  stochastic program with sampled parameters
# Type:         LP, minimize
# Solver size:  101 variables (0 integer), 100 equations, 100 slacks
# Features:     steady-state estimation
# Reference:    364.41238214, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/docs/llm/train.jsonl line 171
#
# The rest of the file is the published script, unchanged.
import numpy as np
from gekko import GEKKO
m = GEKKO()
# Define stochastic parameters
stoch_param = m.Param(value=np.random.normal(0, 1, 100))
# Variable
cost = m.FV()
cost.STATUS = 1
# Objective function
m.Minimize(cost)
# Constraints with stochastic parameters
m.Equation(cost >= stoch_param)
m.options.IMODE=2
m.solve()
