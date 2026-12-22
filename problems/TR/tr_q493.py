# tr_q493
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  small constrained optimization problem
# Type:         QP, minimize
# Solver size:  2 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization
# Reference:    50.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 493
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
x = m.Var(value=0, name='x')
y = m.Var(value=0, name='y')
m.Minimize(x**2 + y**2)
m.Equation(x + y == 10)
m.solve()
