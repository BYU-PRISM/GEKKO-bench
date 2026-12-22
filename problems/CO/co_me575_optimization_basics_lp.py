# co_me575_optimization_basics_lp
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small linear program
# Type:         LP, minimize
# Solver size:  4 variables (0 integer), 2 equations, 1 slack
# Features:     steady-state optimization
# Reference:    3.1999999912, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/OptimizationBasics
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/OptimizationBasics
# three variable cost minimization (LP)
from gekko import GEKKO
m = GEKKO()
x1 = m.Var(value=2,lb=0,ub=2)
x2 = m.Var(value=3,lb=0,ub=2)
x3 = m.Var(value=4,lb=0,ub=2)
m.Equation(x1 + x2 + x3 == 5)
m.Equation(x2 + x3 <= 4)
m.Minimize(0.5*x1 + 0.8*x2 + 0.7*x3)
m.solve(disp=False)

print('Optimal cost: ' + str(m.options.objfcnval))
print('x1: ' + str(x1.value[0]))
print('x2: ' + str(x2.value[0]))
print('x3: ' + str(x3.value[0]))
