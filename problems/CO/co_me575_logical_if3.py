# co_me575_logical_if3
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  conditional function with binary switching
# Type:         MINLP, minimize
# Solver size:  5 variables (1 integer), 3 equations, 2 slacks
# Features:     steady-state optimization; nonlinear equations; square system
# Reference:    1.2987224102, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/LogicalConditions
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/LogicalConditions
# conditional objective with if3 (MINLP)
from gekko import GEKKO
m = GEKKO()
x = m.Var(0.5)
y = m.if3(x-3,6*m.exp(-x)+1,x)
m.Minimize(y)
m.solve()
print(x.value[0],y.value[0])
