# co_me575_python_lp
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small linear program
# Type:         LP, minimize
# Solver size:  4 variables (0 integer), 2 equations, 2 slacks
# Features:     steady-state optimization; square system
# Reference:    -775.00000023, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/PythonOptimization
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/PythonOptimization
# small linear program (LP)
from gekko import GEKKO
m = GEKKO()
G,H = m.Array(m.Var,2,lb=0)
m.Maximize(100*G+125*H)
m.Equation(3*G+6*H<=30)
m.Equation(8*G+4*H<=44)
m.solve(disp=False)

#print solution
print(f'Optimal solution: G = {G.value[0]:.2f}, H = {H.value[0]:.2f}')
print(f'Maximum profit = $ {-m.options.objfcnval:.2f}')
