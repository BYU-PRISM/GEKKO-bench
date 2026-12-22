# co_me575_quasi_newton_quadratic
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small quadratic objective
# Type:         QP, minimize
# Solver size:  2 variables (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/QuasiNewton
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/QuasiNewton
# unconstrained two-variable quadratic (QP)
from gekko import GEKKO
m = GEKKO()
x1 = m.Var(-3)
x2 = m.Var(2)
m.Minimize(x1**2-2*x1*x2+4*x2**2)
m.options.SOLVER = 2 # 1=APOPT, 2=BPOPT, 3=IPOPT
m.solve()
print(x1.value[0],x2.value[0])
