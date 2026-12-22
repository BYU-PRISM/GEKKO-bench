# tr_q238
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  periodic energy storage
# Type:         NLP, minimize
# Solver size:  720 variables (0 integer), 642 equations, 0 slacks
# Time points:  81
# Features:     dynamic optimization; differential equations; Gekko objects: periodic; nonlinear equations
# Reference:    33.713562164, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 238
#
# The rest of the file is the published script, unchanged.
import numpy as np
from gekko import GEKKO
m = GEKKO()
#time
m.time = np.linspace(0,8,81)
#MV
u = m.MV(1,0,5)
u.STATUS = 1
#Vars
t = m.Var(0)
x = m.Var(1)
#periodic constraints
m.periodic(u)
m.periodic(x)
#Equations
m.Equation(t.dt() == 1)
m.Equation(x.dt() == -x + m.cos(t) + u)
#Objective
m.Obj((x-3)**2)
#options
m.options.IMODE = 6
#solve
m.solve()
