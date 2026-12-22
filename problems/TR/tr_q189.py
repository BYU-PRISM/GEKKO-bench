# tr_q189
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  two-stage optimization solved in sequence
# Type:         QP, minimize
# Solver size:  3 variables (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization; 2 solves in sequence
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 189
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Stage 1 variables
x = m.Var(); y = m.Var()
# Stage 1 optimization
m.Minimize(x**2 + y**2)
m.solve()
# Stage 2 based on Stage 1 results
z = m.Var()
m.Minimize(z**2 + x*y)
m.solve()
