# tr_q186
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  custom heuristic function
# Type:         MINLP, minimize
# Solver size:  6 variables (1 integer), 3 equations, 2 slacks
# Features:     steady-state optimization; nonlinear equations
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 186
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Define variables
x = m.Var(); y = m.Var()
# Define a custom heuristic function
def heuristic(x, y):
    return m.if3(x - y, x**2, y**2)
# Apply heuristic in objective function
m.Minimize(heuristic(x, y))
m.solve()
