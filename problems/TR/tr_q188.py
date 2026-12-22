# tr_q188
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  thermal system optimization
# Type:         QP, minimize
# Solver size:  15 variables (0 integer), 10 equations, 0 slacks
# Time points:  6
# Features:     dynamic optimization; differential equations
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 188
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
m.time = [0,1,2,3,4,5]
# Define system variables
temperature = m.Var()
heat_flow = m.Var()
k = 2
# System dynamics
m.Equation(temperature.dt() == -k*temperature + heat_flow)
# Objective (e.g., minimize energy consumption)
m.Minimize(heat_flow**2)
m.options.IMODE=6
m.solve()
