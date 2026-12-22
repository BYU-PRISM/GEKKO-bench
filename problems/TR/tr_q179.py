# tr_q179
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  network flow
# Type:         LP, minimize
# Solver size:  3 variables (0 integer), 3 equations, 0 slacks
# Features:     steady-state optimization; square system
# Reference:    3.6593120067e-08, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 179
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Nodes
nodes = ['A', 'B', 'C']
# Flows
flows = {('A','B'):m.Var(lb=0),
         ('B','C'):m.Var(lb=0),
         ('A','C'):m.Var(lb=0)}
# Objective
m.Minimize(sum(flows.values()))
# Constraints (e.g., conservation of flow)
for node in nodes:
    m.Equation(sum(flows.get((i,node),0) - flows.get((node,i),0) for i in nodes) == 0)
m.solve()
