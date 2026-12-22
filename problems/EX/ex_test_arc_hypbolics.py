# ex_test_arc_hypbolics
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  inverse and hyperbolic functions
# Type:         LP, minimize
# Solver size:  3 variables (0 integer), 3 equations, 0 slacks
# Features:     steady-state optimization; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_arc_hypbolics.py
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
x = [1,2,0.5]
y = m.Array(m.Var,3,value=1)
m.Equation(y[0]==m.asinh(x[0]))
m.Equation(y[1]==m.acosh(x[1]))
m.Equation(y[2]==m.atanh(x[2]))
m.solve(disp=False)
print(y)
