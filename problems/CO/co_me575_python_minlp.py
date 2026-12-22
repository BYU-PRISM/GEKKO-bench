# co_me575_python_minlp
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small MINLP
# Type:         MINLP, minimize
# Solver size:  4 variables (2 integer), 1 equation, 1 slack
# Features:     steady-state optimization
# Reference:    -305.75, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/me575/index.php/Main/PythonOptimization
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/PythonOptimization
# small mixed-integer nonlinear program (MINLP)
from gekko import GEKKO
m = GEKKO() # create GEKKO model
#create integer variables
x1 = m.Var(integer=True,lb=-5,ub=10) 
x2 = m.Var(integer=True,lb=-1,ub=2)
#create continuous variable
x3 = m.Var(lb=0)
m.Minimize(4*x1**2-4*x2*x1**2+x2**2+x1**2-x1+x3**2)
m.Equation(x3*x2>=1)
m.options.SOLVER = 1 # APOPT solver
m.solve(disp=False)
print('x1: ' + str(x1.value[0]))
print('x2: ' + str(x2.value[0]))
print('x3: ' + str(x3.value[0]))
