# ex_test_if3
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  conditional function with binary switching
# Type:         MILP, minimize
# Solver size:  4 variables (1 integer), 3 equations, 2 slacks
# Features:     steady-state optimization; no objective; 2 solves in sequence
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_if3.py
#
# The rest of the file is the published script, unchanged.
import numpy as np
import matplotlib.pyplot as plt
from gekko import GEKKO
m = GEKKO(remote=False)
p = m.Param()

y = m.if3(p-4,p**2,p+1)

# solve with condition<0
p.value = 3 
m.solve(disp=False)
print(y.value)

# solve with condition>=0
p.value = 5 
m.solve(disp=False)   
print(y.value)
