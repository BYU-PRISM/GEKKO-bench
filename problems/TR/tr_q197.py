# tr_q197
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  multi-objective trade-off
# Type:         QP, minimize
# Solver size:  2 variables (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    -50.000000996, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/docs/llm/train.jsonl line 197
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Variables
x = m.Var(lb=0,ub=10); y = m.Var(lb=-2,ub=3)
# Trade-off control
WEIGHTS = [0.5, 0.5]
# Multiple objectives
m.Maximize(WEIGHTS[0]*x**2)
m.Minimize(WEIGHTS[1]*y**2)
# Solve considering the trade-offs between objectives
m.solve()
