# tr_q195
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  dynamic portfolio rebalancing
# Type:         QP, minimize
# Solver size:  29 variables (0 integer), 18 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    -1.00000004, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 195
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
nt = 10  # number of time periods
na = 2   # number of assets
# Variable for asset allocations
assets = m.Array(m.Var,(na,nt),lb=0, ub=1)
assets[0,0] = 1
assets[1,0] = 0
# Rebalancing moves
rebal = m.Array(m.Var,nt-1,lb=-0.5,ub=0.5)
# Dynamic constraints (e.g., rebalancing)
for t in range(1, nt):
    m.Equation(assets[0,t] == assets[0,t-1] - rebal[t-1])
    m.Equation(assets[1,t] == assets[1,t-1] + rebal[t-1])
def rtrns(x):
    return x**2
def risk(x):
    return 2*x
# Objective (e.g., maximize returns, minimize risk)
m.Maximize(rtrns(assets[1,nt-1]))
m.Minimize(risk(assets[0,nt-1]))
# Solve the optimization problem
m.solve()
