# ex_global_optimization_c01
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  nonconvex NLP with two local minima
# Type:         NLP, minimize
# Solver size:  4 variables (0 integer), 2 equations, 1 slack
# Features:     steady-state optimization; quadratic constraints
# Reference:    950.9999998, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/Global_Optimization.ipynb cell 1
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO(remote=False)
x = m.Array(m.Var,3,lb=0)
x1,x2,x3 = x
m.Minimize(1000-x1**2-2*x2**2-x3**2-x1*x2-x1*x3)
m.Equations([8*x1+14*x2+7*x3==56,
             x1**2+x2**2+x3**2>=25])
m.solve(disp=False)
res=[print(f'x{i+1}: {xi.value[0]}') for i,xi in enumerate(x)]
print(f'Objective: {m.options.objfcnval:.2f}')
