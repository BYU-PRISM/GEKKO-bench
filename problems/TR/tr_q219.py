# tr_q219
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  cubic spline interpolation
# Type:         NLP, minimize
# Solver size:  50 variables (0 integer), 50 equations, 0 slacks
# Features:     steady-state estimation; Gekko objects: cspline; no objective; square system; 2 solves in
#               sequence
# Reference:    -1.0345481124, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 219
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
xm = np.array([0,1,2,3,4,5])
ym = np.array([0.1,0.2,0.3,0.5,1.0,0.9])
m = GEKKO()
m.x = m.Param(value=np.linspace(-1,6))
m.y = m.Var()
m.options.IMODE=2
m.cspline(m.x,m.y,xm,ym)
m.solve(disp=False)
p = GEKKO()
p.x = p.Var(value=1,lb=0,ub=5)
p.y = p.Var()
p.cspline(p.x,p.y,xm,ym)
p.Obj(-p.y)
p.solve(disp=False)
