# tr_q182
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  large linear program
# Type:         LP, minimize
# Solver size:  2,001 variables (0 integer), 1,001 equations, 1,000 slacks
# Features:     steady-state optimization; Gekko objects: sum; square system
# Reference:    999.99999001, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 182
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Define a large number of variables
vars = [m.Var(lb=0) for _ in range(1000)]
# Objective function
m.Minimize(m.sum(vars))
# Constraints
for v in vars:
    m.Equation(v >= 1)
m.solve()
