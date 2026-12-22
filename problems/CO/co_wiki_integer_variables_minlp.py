# co_wiki_integer_variables_minlp
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small MINLP
# Type:         MINLP, minimize
# Solver size:  2 variables (2 integer), 0 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    -305.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/wiki/index.php/Main/IntegerBinaryVariables
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Main/IntegerBinaryVariables
# small MINLP integer variables (MINLP)
from gekko import GEKKO
m = GEKKO() # create GEKKO model
# create integer variables
x1 = m.Var(integer=True,lb=-5,ub=10) 
x2 = m.Var(integer=True,lb=-1,ub=2)
m.Minimize(4*x1**2-4*x2*x1**2+x2**2+x1**2-x1+1)
m.options.SOLVER = 1 # APOPT solver
m.solve()
print('x1: ' + str(x1.value[0]))
print('x2: ' + str(x2.value[0]))
