# tr_q181
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  supply chain transportation
# Type:         LP, minimize
# Solver size:  6 variables (0 integer), 4 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    250.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 181
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Variables for supply, demand, and transportation
supply = {'Factory1':m.Var(), 'Factory2':m.Var()}
demand = {'CityA':100, 'CityB':150}
transport = {('Factory1','CityA'):m.Var(lb=0), ('Factory1','CityB'):m.Var(lb=0), ('Factory2','CityA'):m.Var(lb=0), ('Factory2','CityB'):m.Var(lb=0)}
# Minimize transportation cost
m.Minimize(sum(transport.values()))
# Supply constraints
m.Equation(supply['Factory1'] == sum(transport[('Factory1',d)] for d in demand))
m.Equation(supply['Factory2'] == sum(transport[('Factory2',d)] for d in demand))
# Demand constraints
for d in demand:
    m.Equation(sum(transport[(s,d)] for s in supply) == demand[d])
m.solve()
