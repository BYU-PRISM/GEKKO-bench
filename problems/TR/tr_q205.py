# tr_q205
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  vehicle routing
# Type:         MILP, minimize
# Solver size:  9 variables (6 integer), 5 equations, 3 slacks
# Features:     steady-state optimization
# Reference:    2.99999996, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 205
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
vehicles = 3
destinations = 2
max_destinations_per_vehicle = 4
distance_matrix = [[1,2,3,4],[2,5,2,1],[1,2,3,2]]
# Variables for vehicle routes
routes = [[m.Var(lb=0, ub=1, integer=True) for j in range(destinations)] for i in range(vehicles)]
# Constraints for each vehicle and destination
for i in range(vehicles):
    m.Equation(sum(routes[i]) <= max_destinations_per_vehicle)
for j in range(destinations):
    m.Equation(sum(routes[i][j] for i in range(vehicles)) == 1)
# Objective function (e.g., minimize distance or time)
m.Minimize(sum(distance_matrix[i][j] * routes[i][j] for i in range(vehicles) for j in range(destinations)))
# Solve the vehicle routing problem
m.solve()
