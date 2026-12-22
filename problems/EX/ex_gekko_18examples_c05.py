# ex_gekko_18examples_c05
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  Hock-Schittkowski problem 71
# Type:         NLP, minimize
# Solver size:  5 variables (0 integer), 2 equations, 1 slack
# Features:     steady-state optimization; nonlinear equations
# Reference:    17.014017127, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/gekko_18examples.ipynb cell 5
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO() # Initialize gekko
# Use IPOPT solver (default)
m.options.SOLVER = 3
# Change to parallel linear solver
#m.solver_options = ['linear_solver ma97']
# Initialize variables
x1 = m.Var(value=1,lb=1,ub=5)
x2 = m.Var(value=5,lb=1,ub=5)
x3 = m.Var(value=5,lb=1,ub=5)
x4 = m.Var(value=1,lb=1,ub=5)
# Equations
m.Equation(x1*x2*x3*x4>=25)
m.Equation(x1**2+x2**2+x3**2+x4**2==40)
m.Obj(x1*x4*(x1+x2+x3)+x3) # Objective
m.options.IMODE = 3 # Steady state optimization
m.solve(disp=False) # Solve
print('Results')
print('x1: ' + str(x1.value))
print('x2: ' + str(x2.value))
print('x3: ' + str(x3.value))
print('x4: ' + str(x4.value))
print('Objective: ' + str(m.options.objfcnval))
