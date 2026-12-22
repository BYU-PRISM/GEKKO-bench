# co_wiki_conditional_if3
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  conditional function with binary switching
# Type:         MINLP, minimize
# Solver size:  5 variables (1 integer), 3 equations, 2 slacks
# Features:     steady-state optimization; quadratic constraints; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Main/ConditionalStatements
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Main/ConditionalStatements
# conditional objective with if3 binary (MINLP)
from gekko import GEKKO
m = GEKKO()
x = m.Var()
y = m.if3(x,-x,2*x)
m.Minimize(y)
m.options.SOLVER = 1
m.solve()
print(x.value,y.value)
