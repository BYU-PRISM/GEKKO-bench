# tr_q184
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  dynamic resource allocation
# Type:         QP, minimize
# Solver size:  7 variables (0 integer), 6 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    90.99999958, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 184
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Time horizon
m.time = [0, 1, 2, 3, 5, 8, 10]
# Resources
resources = [m.Var(lb=0) for _ in m.time]
# Change
change = 1
# Dynamic allocation constraint
for t in range(1, len(m.time)):
    m.Equation(resources[t] == resources[t-1] + change)
# Objective function
def objective(resources):
    return sum([r**2 for r in resources])
m.Minimize(objective(resources))
m.solve()
