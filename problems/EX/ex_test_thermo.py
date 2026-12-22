# ex_test_thermo
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  thermophysical properties
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 3 equations, 0 slacks
# Features:     steady-state optimization; Gekko objects: thermo_lvp thermo_mw; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/test_thermo.py
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO, chemical

m = GEKKO()

c = chemical.Properties(m)

# add compounds
c.compound('water')
c.compound('hexane')
c.compound('heptane')

# molecular weight
mw = c.thermo('mw')

# liquid vapor pressure
T = m.Param(value=310)
vp = c.thermo('lvp',T)

m.solve(disp=False)

print(mw)
print(vp)

