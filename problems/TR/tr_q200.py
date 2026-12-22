# tr_q200
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  environmental system control
# Type:         LP, minimize
# Solver size:  20 variables (0 integer), 20 equations, 0 slacks
# Time points:  6
# Features:     dynamic optimization; differential equations; square system
# Reference:    15.5625, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 200
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
m.time = [0,1,2,3,4,5]
# Variables representing environmental factors
pollution = m.Var(); resource_usage = m.Var()
decay_rate = 1; pollution_source = 2
resource_consumption_rate = 0.5
# Environmental dynamics
m.Equation(pollution.dt() == -decay_rate * pollution + pollution_source)
m.Equation(resource_usage.dt() == resource_consumption_rate)
# Objective function (e.g., minimize pollution and resource usage)
m.Minimize(pollution + resource_usage)
# Solve for optimal environmental management
m.options.IMODE=6
m.solve()
