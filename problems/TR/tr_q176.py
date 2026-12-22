# tr_q176
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  objective written as a Python function
# Type:         NLP, minimize
# Solver size:  1 variable (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization
# Reference:    -0.23246557516, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 176
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()
# Define your nonlinear function
def custom_func(x):
    return x**2 + m.sin(x)
# Variables
x = m.Var()
# Apply the custom function
y = custom_func(x)
# Objective
m.Minimize(y)
# Solve
m.solve()
