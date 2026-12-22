# tr_q190
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  chemical reaction process with adjustable feed
# Type:         NLP, minimize
# Solver size:  55 variables (0 integer), 50 equations, 0 slacks
# Time points:  6
# Features:     dynamic optimization; differential equations; quadratic constraints
# Reference:    2.2405130906e-06, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 190
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
m.time = [0,1,2,3,4,5]
# Concentrations of reactants and products
A = m.Var(5); B = m.Var(0); C = m.Var(0)
k1 = 1; k2 = 1.5
# Adjustable inflow
inflow = m.MV(lb=0,ub=1); inflow.STATUS=1
# Reaction kinetics
m.Equation(A.dt() == -k1*A*B + inflow)
m.Equation(B.dt() == -k1*A*B + k2*C)
m.Equation(C.dt() == k1*A*B - k2*C)
# Objective (e.g., maximize product B)
m.Maximize(B)
m.options.IMODE=6
m.solve()
