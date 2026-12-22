# tr_q192
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  energy system with storage limits
# Type:         NLP, minimize
# Solver size:  1,601 variables (0 integer), 1,401 equations, 400 slacks
# Time points:  101
# Features:     dynamic optimization; differential equations; Gekko objects: periodic
# Reference:    2045.2246396, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 192
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
m = GEKKO(remote=False)
m.time = np.linspace(0,1,101)
g = m.FV(); g.STATUS = 1 # production
s = m.Var(1e-2, lb=0)    # storage inventory
store = m.Var()          # store energy rate
s_in = m.Var(lb=0)       # store slack variable
recover = m.Var()        # recover energy rate
s_out = m.Var(lb=0)         # recover slack variable
eta = 0.7
d = m.Param(-2*np.sin(2*np.pi*m.time)+10)
m.periodic(s)
m.Equations([g + recover/eta - store >= d,
             g - d == s_out - s_in,
             store == g - d + s_in,
             recover == d - g + s_out,
             s.dt() == store - recover/eta,
             store * recover <= 0])
m.Minimize(g)
m.options.SOLVER   = 1
m.options.IMODE    = 6
m.options.NODES    = 3
m.solve()
