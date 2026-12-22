# ex_rosenbrock
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  Rosenbrock function
# Type:         NLP, minimize
# Solver size:  2 variables (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    1.0095039839e-15, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/rosenbrock.py
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO(remote=True)
x = m.Var(0); y=m.Var(0); a=1; b=100
m.Minimize((1-x)**2 + 100*(y-x**2)**2)
m.solve(disp=False)
print(x.value[0],y.value[0])
