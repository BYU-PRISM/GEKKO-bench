# tr_q172
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  differential-algebraic equation system
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 2 equations, 0 slacks
# Features:     steady-state optimization; differential equations; quadratic constraints; no objective
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 172
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Variables
x = m.Var(); y = m.Var(); z = m.Var()
# Differential equation
m.Equation(z * x.dt() == y)
# Algebraic equation
m.Equation(z == x+y)
m.solve()
