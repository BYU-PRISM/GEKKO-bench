# tr_q217
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  linear equations
# Type:         LP, minimize
# Solver size:  2 variables (0 integer), 2 equations, 0 slacks
# Features:     steady-state optimization; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 217
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()            # create GEKKO model
x = m.Var()            # define new variable, default=0
y = m.Var()            # define new variable, default=0
m.Equations([3*x+2*y==1, x+2*y==0])  # equations
m.solve(disp=False)    # solve
print(x.value,y.value) # print solution
