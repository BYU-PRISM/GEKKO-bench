# tr_q215
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  process with several operating modes
# Type:         NLP, minimize
# Solver size:  6,501 variables (0 integer), 6,000 equations, 1,000 slacks
# Time points:  501
# Features:     dynamic optimization; differential equations; nonlinear equations
# Reference:    2158.128233, local (the published script with its own solver choice, last solve)
# Checked:      one solver finished
# Source:       gekko/docs/llm/train.jsonl line 215
#
# The rest of the file is the published script, unchanged.
import numpy as np
from gekko import GEKKO
m = GEKKO()
nt = 501
tm = np.linspace(0,1,nt)
m.time = tm
# Variables
x1 = m.Var(value=np.pi/2.0)
x2 = m.Var(value=4.0)
x3 = m.Var(value=0.0)
p = np.zeros(nt)
p[-1] = 1.0
final = m.Param(value=p)
# FV
tf = m.FV(value=1.0,lb=0.1,ub=100.0)
tf.STATUS = 1
# MV
u = m.MV(value=0,lb=-2,ub=2)
u.STATUS = 1
m.Equation(x1.dt()==u*tf)
m.Equation(x2.dt()==m.cos(x1)*tf)
m.Equation(x3.dt()==m.sin(x1)*tf)
m.Equation(x2*final<=0)
m.Equation(x3*final<=0)
m.Minimize(tf)
m.options.IMODE = 6
m.solve()
print('Final Time:' + str(tf.value[0]))
tm = tm * tf.value[0]
