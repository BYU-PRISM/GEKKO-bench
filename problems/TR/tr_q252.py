# tr_q252
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  repeated solve after clearing the run directory
# Type:         NLP, minimize
# Solver size:  2 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; quadratic constraints; 2 solves in sequence
# Reference:    5.4699139733e-18, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 252
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import time
m = GEKKO()
x = m.Var()
y = m.Var()
m.Equation(x**2==y)
m.Obj((y-2)**2)
m.solve()
# open folder and view contents for 3 seconds
m.open_folder()
time.sleep(3)
# clear directory (remove files) and solve again
m.clear()
m.solve()
# remove directory and files after 3 seconds
time.sleep(3)
m.cleanup()
