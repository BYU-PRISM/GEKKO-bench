# co_pdc_nlp_hs71
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  Hock-Schittkowski problem 71
# Type:         NLP, minimize
# Solver size:  5 variables (0 integer), 2 equations, 1 slack
# Features:     steady-state optimization; nonlinear equations
# Reference:    17.014017127, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/pdc/index.php/Main/NonlinearProgramming
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/pdc/index.php/Main/NonlinearProgramming
# Hock-Schittkowski 71 nonlinear program (NLP)
from gekko import GEKKO    
m = GEKKO(remote=False)

# create variables
x1,x2,x3,x4 = m.Array(m.Var,4,lb=1,ub=5)

# initial values
x1.value = 1; x2.value = 5; x3.value = 5; x4.value = 1

m.Equation(x1*x2*x3*x4>=25)
m.Equation(x1**2+x2**2+x3**2+x4**2==40)
m.Minimize(x1*x4*(x1+x2+x3)+x3)
m.solve(disp=False)

print('Results')
print('x1: ' + str(x1.value[0])); print('x2: ' + str(x2.value[0]))
print('x3: ' + str(x3.value[0])); print('x4: ' + str(x4.value[0]))
