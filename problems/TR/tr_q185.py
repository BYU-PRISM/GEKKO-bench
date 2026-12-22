# tr_q185
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  multimodal objective
# Type:         NLP, minimize
# Solver size:  1 variable (0 integer), 0 equations, 0 slacks
# Features:     steady-state optimization; 20 solves in sequence
# Reference:    -1.9576884839, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 185
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO(remote=False)
# Variable
t = m.Var()
# Multi-modal objective function
m.Minimize(m.sin(0.2*t) + m.cos(0.5*t))
# Solve with different initial guesses to explore landscape
for i in range(-10, 10):
    t.value = i
    m.solve(disp=False)
    print(f'{i}:{m.options.OBJFCNVAL}')
