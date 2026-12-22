# tr_q202
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  nonlinear system with several local minima
# Type:         NLP, minimize
# Solver size:  1 variable (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization; 20 solves in sequence
# Reference:    1.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 202
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
m = GEKKO(remote=False)
# Variable
x = m.Var(lb=-10,ub=10)
# Nonlinear objective function with multiple minima
m.Minimize(x*m.sin(x)**2 + m.cos(x)**2)
# Solve with different initial guesses to find global minimum
for initial_value in range(-10, 10):
    x.value = initial_value
    m.solve(disp=False)
    print(f'initial_value:{initial_value} '+
          f'x:{np.round(x.value[0],2)} '+
          f'Objective:{np.round(m.options.OBJFCNVAL,2)}')
