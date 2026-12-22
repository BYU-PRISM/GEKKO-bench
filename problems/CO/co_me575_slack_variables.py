# co_me575_slack_variables
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  small problem with slack variables
# Type:         NLP, minimize
# Solver size:  3 variables (0 integer), 2 equations, 1 slack
# Features:     steady-state optimization; quadratic constraints; square system
# Reference:    -8.3398004587e-13, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/SlackVariables
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/SlackVariables
# slack variable cost minimization (NLP)
# Solve slack variable problem
#  Minimize   total_cost
#  Subject to supply < b
from gekko import GEKKO

b = 5
m = GEKKO(remote=False)
supply = m.Var()
total_cost = m.Var()

m.Equation(supply<b)
m.Equation(total_cost==(supply-2)**2)
m.Minimize(total_cost)

m.solve()

print(supply.value[0])
print(total_cost.value[0])
