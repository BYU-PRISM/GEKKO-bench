# co_wiki_mpec_sign2
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  sign function by complementarity
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; Gekko objects: sign; nonsmooth; no objective
# Reference:    -3.9588321222e-05, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/wiki/index.php/Apps/MpecExamples
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/MpecExamples
# sign function with MPCC (NLE)
from gekko import GEKKO
m = GEKKO()
x = m.Param(-2)
# use sign2 to define a new variable
y = m.sign2(x)
m.solve()  # solve
print('x: ' + str(x.value))
print('y: ' + str(y.value))
