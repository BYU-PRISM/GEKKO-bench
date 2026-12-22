# co_wiki_conditional_if2
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  conditional function by complementarity
# Type:         NLP, minimize
# Solver size:  6 variables (0 integer), 3 equations, 0 slacks
# Features:     steady-state optimization; Gekko objects: sign; nonsmooth
# Reference:    -1.1799377885e-05, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/wiki/index.php/Main/ConditionalStatements
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Main/ConditionalStatements
# conditional objective with if2 MPCC (NLP)
from gekko import GEKKO
m = GEKKO()
x = m.Var()
y = m.if2(x,-x,2*x)
m.Minimize(y)
m.solve()
print(x.value,y.value)
