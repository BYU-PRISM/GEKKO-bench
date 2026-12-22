# co_me575_python_minlp_sos1
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small MINLP with a special ordered set
# Type:         MINLP, minimize
# Solver size:  8 variables (5 integer), 3 equations, 1 slack
# Features:     steady-state optimization
# Reference:    -1562.9230178, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/PythonOptimization
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/PythonOptimization
# MINLP with special ordered set (MINLP)
from gekko import GEKKO
m = GEKKO() # create GEKKO model
#integer variable
x1 = m.Var(integer=True,lb=-5,ub=10) 
#create Special Ordered Set variable
x2 = m.sos1([0.5, 1.15, 2.6, 5.2])
#continuous variable
x3 = m.Var(lb=0)
m.Minimize(4*x1**2-4*x2*x1**2+x2**2+x1**2-x1+x3**2)
m.Equation(x3*x2>=1)
m.options.SOLVER = 1 # APOPT solver
m.solve(disp=False)
print('x1: ' + str(x1.value[0]))
print('x2: ' + str(x2.value[0]))
print('x3: ' + str(x3.value[0]))
