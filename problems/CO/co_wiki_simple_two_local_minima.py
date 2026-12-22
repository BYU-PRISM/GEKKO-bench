# co_wiki_simple_two_local_minima
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small problem with two local minima
# Type:         NLP, minimize
# Solver size:  4 variables (0 integer), 2 equations, 1 slack
# Features:     steady-state optimization; quadratic constraints
# Reference:    950.9999998, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/wiki/index.php/Apps/SimpleExamples
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Apps/SimpleExamples
# test problem with two local minima (NLP)
from gekko import GEKKO
m = GEKKO(remote=False)
x1,x2,x3 = m.Array(m.Var,3,lb=0)
m.Minimize(1000-x1**2-2*x2**2-x3**2-x1*x2-x1*x3)
m.Equations([8*x1+14*x2+7*x3==56,
             x1**2+x2**2+x3**2>=25])
m.solve(disp=False)
print(x1.value,x2.value,x3.value)
