# tr_q177
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  robust optimization with an uncertain parameter
# Type:         QP, minimize
# Solver size:  5 variables (0 integer), 4 equations, 4 slacks
# Features:     steady-state estimation
# Reference:    15.999999877, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 177
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Variables
x = m.FV(); x.STATUS=1
# Uncertain parameter
a = m.Param(value=[1,1.5,2,0.75])
# Constraint including uncertainty
m.Equation(x >= a)
# Objective
m.Minimize(x**2)
# Solve with different values of 'a'
m.options.IMODE=2
m.solve()
