# co_wiki_ex_solver_selection_nle
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  nonlinear equations
# Type:         NLP, minimize
# Solver size:  1 variable (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; quadratic constraints; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Main/GekkoPythonOptimization
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Main/GekkoPythonOptimization
# single quadratic equation solver selection (NLE)
from gekko import GEKKO
m = GEKKO()           # create GEKKO model
y = m.Var(value=2)    # define new variable, initial value=2
m.Equation(y**2==1)   # define new equation
m.options.SOLVER=1    # change solver (1=APOPT,3=IPOPT)
m.solve(disp=False)
print('y: ' + str(y.value)) # print variable value
