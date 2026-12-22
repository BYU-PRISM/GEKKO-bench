# tr_q535
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  small mixed-integer problem
# Type:         MINLP, minimize
# Solver size:  2 variables (2 integer), 0 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    1.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/docs/llm/train.jsonl line 535
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO() # create GEKKO model
# create integer variables
x1 = m.Var(integer=True,lb=-1,ub=1)
x2 = m.Var(integer=True,lb=-1,ub=2)
m.Minimize(4*x1**2-4*x2*x1**2+x2**2+x1**2-x1+1)
m.options.SOLVER = 1 # APOPT solver
m.solve()
print('x1: ' + str(x1.value[0]))
print('x2: ' + str(x2.value[0]))
