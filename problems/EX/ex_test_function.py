# ex_test_function
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  objective written as a Python function
# Type:         NLP, minimize
# Solver size:  18 variables (0 integer), 13 equations, 1 slack
# Features:     steady-state optimization; Gekko objects: sum; quadratic constraints
# Reference:    2.3515151887, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_function.py
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO

m = GEKKO()

def f(x,c):
    y = m.sum([(xi-c)**2 for xi in x])
    return y

x1 = m.Array(m.Var,5)
p  = 2.1

m.Minimize(f(x1,p))
m.Equation(f(x1,0)<=10)

m.solve()

print(x1)
