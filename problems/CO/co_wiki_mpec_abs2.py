# co_wiki_mpec_abs2
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  absolute value by complementarity
# Type:         NLP, minimize
# Solver size:  7 variables (0 integer), 5 equations, 0 slacks
# Features:     steady-state optimization; Gekko objects: abs; nonsmooth; no objective
# Reference:    -3.6946995152e-05, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/wiki/index.php/Apps/MpecExamples
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/MpecExamples
# absolute value with MPCC (NLE)
from gekko import GEKKO
m = GEKKO()
x = m.Param(-2)
# use abs2 to define a new variable
y = m.abs2(x)
# use abs2 in an equation 
z = m.Var()
m.Equation(z==m.abs2(x)+1)
m.solve() # solve
print('x: ' + str(x.value))
print('y: ' + str(y.value))
print('z: ' + str(z.value))
