# tr_q249
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  cubic spline approximation
# Type:         NLP, minimize
# Solver size:  2 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; Gekko objects: cspline
# Reference:    -17.471540572, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/docs/llm/train.jsonl line 249
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
# function to generate data for cspline
def f(x):
    return 3*np.sin(x) - (x-3)
x_data = np.random.rand(50)*10+10
y_data = f(x_data)
c = GEKKO()
x = c.Var(value=np.random.rand(1)*10+10)
y = c.Var()
c.cspline(x,y,x_data,y_data,True)
c.Obj(y)
c.options.IMODE = 3
c.options.CSV_READ = 0
c.options.SOLVER = 3
c.solve(disp=True)
