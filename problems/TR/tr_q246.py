# tr_q246
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  two-dimensional B-spline approximation
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; Gekko objects: bspline
# Reference:    -1.0000000341, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/docs/llm/train.jsonl line 246
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
#knots and coeffs
m = GEKKO(remote=False)
tx = [ -1, -1, -1, -1,  1,  1,  1,  1]
ty = [ -1, -1, -1, -1,  1,  1,  1,  1]
c = [1.0, 0.33333333, -0.33333333, -1.0, 0.33333333, 0.11111111, -0.11111111,
 -0.33333333, -0.33333333, -0.11111111, 0.11111111, 0.33333333, -1.0, -0.33333333,
 0.33333333, 1.0]
x = m.Var(0.5,-10,10)
y = m.Var(0.5,-10,10)
z = m.Var(2)
m.bspline(x,y,z,tx,ty,c,data=False)
m.Obj(z)
m.solve()
