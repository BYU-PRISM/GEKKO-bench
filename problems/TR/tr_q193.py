# tr_q193
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  manufacturing with limited resources
# Type:         NLP, minimize
# Solver size:  5 variables (0 integer), 2 equations, 1 slack
# Features:     steady-state optimization; nonlinear equations
# Reference:    17.014017127, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 193
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO(remote=False)
x = m.Array(m.Var,4,value=1,lb=1,ub=5)
x1,x2,x3,x4 = x
# change initial values
x2.value = 5; x3.value = 5
m.Equation(x1*x2*x3*x4>=25)
m.Equation(x1**2+x2**2+x3**2+x4**2==40)
m.Minimize(x1*x4*(x1+x2+x3)+x3)
m.solve()
print('x:', x)
print('Objective:',m.options.OBJFCNVAL)
