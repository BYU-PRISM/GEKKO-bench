# ex_test_sos1
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  special ordered set
# Type:         MILP, minimize
# Solver size:  5 variables (4 integer), 2 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    19.05, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_sos1.py
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
y = m.sos1([19.05, 25.0, 29.3, 30.2])
m.Obj(y) # select the minimum value
m.solve()
print(y.value)
