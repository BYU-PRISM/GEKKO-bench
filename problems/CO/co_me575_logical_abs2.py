# co_me575_logical_abs2
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  absolute value by complementarity
# Type:         NLP, minimize
# Solver size:  4 variables (0 integer), 2 equations, 0 slacks
# Features:     steady-state optimization; Gekko objects: abs; nonsmooth
# Reference:    9.000007585, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/LogicalConditions
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/LogicalConditions
# absolute value with abs2 MPCC (NLP)
from gekko import GEKKO
# define new GEKKO model
m = GEKKO()
# calculate x to minimize objective
x = m.Var(1)
# use abs2 to define y
y = m.abs2(x)
# define objective to minimize
m.Minimize((y+3)**2)
# solve
m.solve()
# print solution
print('x: ' + str(x.value))
print('y: ' + str(y.value))
