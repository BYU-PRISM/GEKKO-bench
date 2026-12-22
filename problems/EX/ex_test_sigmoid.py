# ex_test_sigmoid
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  sigmoid function
# Type:         QP, minimize
# Solver size:  2 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_sigmoid.py
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO(remote=False)
x,y = m.Array(m.Var,2)
m.Equation(y==m.sigmoid(x))
m.Minimize((y-0.2)**2)
m.solve()
print(x.value[0],y.value[0])
