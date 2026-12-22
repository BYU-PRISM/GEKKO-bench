# co_wiki_mpec_min2
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  minimum of two values by complementarity
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 2 equations, 0 slacks
# Features:     steady-state optimization; Gekko objects: min; nonsmooth; no objective
# Reference:    -9.8210664121e-06, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Apps/MpecExamples
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/MpecExamples
# min selector with MPCC (NLE)
from gekko import GEKKO
m = GEKKO()
x1 = m.Param(-2)
x2 = m.Param(-1)
# use min2
y = m.min2(x1,x2)
m.solve() # solve
print('x1: ' + str(x1.value))
print('x2: ' + str(x2.value))
print('y: '  + str(y.value))
