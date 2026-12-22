# co_me575_minimax
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  minimax problem
# Type:         LP, minimize
# Solver size:  7 variables (0 integer), 4 equations, 3 slacks
# Features:     steady-state optimization; square system
# Reference:    4.9999999901, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/MiniMax
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/MiniMax
# minimax linear problem (LP)
from gekko import GEKKO
m = GEKKO(remote=False)
x1,x2,x3,Z = m.Array(m.Var,4)
m.Minimize(Z)
m.Equation(x1+x2+x3==15)
m.Equations([Z>=x1,Z>=x2,Z>=x3])
m.solve()
print('x1: ',x1.value[0])
print('x2: ',x2.value[0])
print('x3: ',x3.value[0])
print('Z:  ',Z.value[0])
