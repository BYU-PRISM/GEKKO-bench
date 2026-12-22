# tr_q175
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  bilevel optimization
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 1 equation, 1 slack
# Features:     steady-state optimization; quadratic constraints
# Reference:    -0.25000000999, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 175
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Upper level
x = m.Var()
m.Minimize(x)
# Lower level
y = m.Var()
m.Minimize(y)
# Upper level constraint influenced by lower level
m.Equation(x >= y**2)
# Solve
m.solve()
