# tr_q221
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  nonlinear regression
# Type:         NLP, minimize
# Solver size:  31 variables (0 integer), 30 equations, 0 slacks
# Features:     steady-state estimation; L1-norm objective; nonlinear equations
# Reference:    9.8837207273, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 221
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
# measurements
xm = np.array([0,1,2,3,4,5])
ym = np.array([0.1,0.2,0.3,0.5,0.8,2.0])
m = GEKKO()
# parameters
x = m.Param(value=xm)
a = m.FV()
a.STATUS=1
# variables
y = m.CV(value=ym)
y.FSTATUS=1
# regression equation
m.Equation(y==0.1*m.exp(a*x))
# regression mode
m.options.IMODE = 2
# optimize
m.solve(disp=False)
# print parameters
print('Optimized, a = ' + str(a.value[0]))
