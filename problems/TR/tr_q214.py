# tr_q214
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  resource allocation with nonlinear constraints (economic optimal control)
# Type:         NLP, minimize
# Solver size:  7,000 variables (0 integer), 6,500 equations, 0 slacks
# Time points:  501
# Features:     dynamic optimization; differential equations; nonlinear equations
# Reference:    -106906.08335, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 214
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
# create GEKKO model
m = GEKKO()
# time points
n=501
m.time = np.linspace(0,10,n)
# constants
E = 1
c = 17.5
r = 0.71
k = 80.5
U_max = 20
# fishing rate
u = m.MV(value=1,lb=0,ub=1)
u.STATUS = 1
u.DCOST = 0
# fish population
x = m.Var(value=70)
# fish population balance
m.Equation(x.dt() == r*x*(1-x/k)-u*U_max)
# objective (profit)
J = m.Var(value=0)
# final objective
Jf = m.FV()
Jf.STATUS = 1
m.Connection(Jf,J,pos2='end')
m.Equation(J.dt() == (E-c/x)*u*U_max)
# maximize profit
m.Maximize(Jf)
# options
m.options.IMODE = 6  # optimal control
m.options.NODES = 3  # collocation nodes
m.options.SOLVER = 3 # solver (IPOPT)
# solve optimization problem
m.solve()
# print profit
print('Optimal Profit:' + str(Jf.value[0]))
