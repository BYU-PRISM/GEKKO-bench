# co_wiki_sos1_minlp
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small MINLP with a special ordered set
# Type:         MINLP, minimize
# Solver size:  6 variables (5 integer), 2 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    -1561.96, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Main/IntegerBinaryVariables
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Main/IntegerBinaryVariables
# small MINLP special ordered set (MINLP)
from gekko import GEKKO
m = GEKKO() # create GEKKO model
x1 = m.Var(integer=True,lb=-5,ub=10) 
# create Special Ordered Set variable
x2 = m.sos1([0.5, 1.15, 2.6, 5.2])
m.Minimize(4*x1**2-4*x2*x1**2+x2**2+x1**2-x1+1)
m.options.SOLVER = 1 # APOPT solver
m.solve()
print('x1: ' + str(x1.value[0]))
print('x2: ' + str(x2.value[0]))
