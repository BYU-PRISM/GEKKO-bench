# co_wiki_bspline_minimize
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  minimum of a B-spline surface
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; Gekko objects: bspline
# Reference:    -1.0000000004, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/wiki/index.php/Main/ObjectBspline
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/wiki/index.php/Main/ObjectBspline
# minimize over 2D B-spline surface (NLP)
from gekko import GEKKO
import numpy as np

#knots and coeffs
m = GEKKO(remote=False)

tx = [ -1, -1, -1, -1,  1,  1,  1,  1]
ty = [ -1, -1, -1, -1,  1,  1,  1,  1]
c = [1.0, 0.33333333, -0.33333333, -1.0, 0.33333333, 0.11111111, -0.11111111,
 -0.33333333, -0.33333333, -0.11111111, 0.11111111, 0.33333333, -1.0, -0.33333333,
 0.33333333, 1.0]

x = m.Var(0.5,-1,1)
y = m.Var(0.5,-1,1)
z = m.Var(2)

m.bspline(x,y,z,tx,ty,c,data=False)

m.Minimize(z)

m.solve()
