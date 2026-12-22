# tr_q180
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  multi-objective optimization
# Type:         QP, minimize
# Solver size:  2 variables (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 180
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Variables
x = m.Var(); y = m.Var()
# Objectives
m.Minimize(x**2)
m.Minimize(y**2)
# Pareto optimization
m.solve()
