# tr_q218
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  nonlinear equations
# Type:         NLP, minimize
# Solver size:  2 variables (0 integer), 2 equations, 0 slacks
# Features:     steady-state optimization; quadratic constraints; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 218
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()             # create GEKKO model
x = m.Var(value=0)      # define new variable, initial value=0
y = m.Var(value=1)      # define new variable, initial value=1
m.Equations([x + 2*y==0, x**2+y**2==1]) # equations
m.solve(disp=False)     # solve
print([x.value[0],y.value[0]]) # print solution
