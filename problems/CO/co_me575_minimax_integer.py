# co_me575_minimax_integer
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  minimax problem with integer variables
# Type:         MILP, minimize
# Solver size:  7 variables (4 integer), 4 equations, 3 slacks
# Features:     steady-state optimization; square system
# Reference:    6.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/me575/index.php/Main/MiniMax
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/MiniMax
# minimax with integer variables (MILP)
from gekko import GEKKO
m = GEKKO(remote=False)
x1,x2,x3,Z = m.Array(m.Var,4,integer=True)
m.Minimize(Z)
m.Equation(x1+x2+x3==16)
m.Equations([Z>=x1,Z>=x2,Z>=x3])
m.options.solver=1
m.solve()
print('x1: ',x1.value[0])
print('x2: ',x2.value[0])
print('x3: ',x3.value[0])
print('Z:  ',Z.value[0])
