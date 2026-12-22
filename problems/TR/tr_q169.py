# tr_q169
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  small mixed-integer nonlinear program
# Type:         MINLP, minimize
# Solver size:  7 variables (2 integer), 4 equations, 3 slacks
# Features:     steady-state optimization; quadratic constraints; square system
# Reference:    1.5537616779e-27, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 169
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
x = m.Var(integer=True)
y = m.Var()
m.Minimize(x**2 + y**2)
m.Equation(y >= (1 - m.abs3(x-3)) * 10)
m.solve()
