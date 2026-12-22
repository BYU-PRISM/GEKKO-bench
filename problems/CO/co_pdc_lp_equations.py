# co_pdc_lp_equations
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small linear program, equation form
# Type:         LP, minimize
# Solver size:  4 variables (0 integer), 2 equations, 2 slacks
# Features:     steady-state optimization; square system
# Reference:    -775.00000017, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/pdc/index.php/Main/LinearProgramming
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/pdc/index.php/Main/LinearProgramming
# production LP with equations (LP)
from gekko import GEKKO
m = GEKKO()
x1 = m.Var(lb=0, ub=5) # Product 1
x2 = m.Var(lb=0, ub=4) # Product 2
m.Maximize(100*x1+125*x2) # Profit function
m.Equation(3*x1+6*x2<=30) # Units of A
m.Equation(8*x1+4*x2<=44) # Units of B
m.solve(disp=False)
p1 = x1.value[0]; p2 = x2.value[0]
print ('Product 1 (x1): ' + str(p1))
print ('Product 2 (x2): ' + str(p2))
print ('Profit        : ' + str(100*p1+125*p2))
