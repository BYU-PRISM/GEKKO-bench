# co_me575_logical_binary_opt
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  logical conditions with binary variables
# Type:         MINLP, minimize
# Solver size:  5 variables (1 integer), 3 equations, 2 slacks
# Features:     steady-state optimization; quadratic constraints; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/LogicalConditions
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/LogicalConditions
# absolute value with binary variable (MINLP)
from gekko import GEKKO
# define new GEKKO model
m = GEKKO()
# calculate x to minimize objective
x = m.Var(1.0)
# define new binary variable
intb = m.Var(0,lb=0,ub=1,integer=True)
# define y
y = m.Var()
# define equations
m.Equation((1-intb)*x <= 0)
m.Equation(intb * (-x) <= 0)
# output
m.Equation(y==(1-intb)*(-x) + intb*x)
# solve with APOPT (MINLP solver)
m.options.SOLVER=1
m.solve()
# print solution
print('x: ' + str(x.value))
print('intb: ' + str(intb.value))
print('y: ' + str(y.value))
