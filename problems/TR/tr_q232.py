# tr_q232
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  single-equation test of the installation
# Type:         LP, minimize
# Solver size:  1 variable (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; no objective; square system
# Reference:    0.0, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/docs/llm/train.jsonl line 232
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
m = GEKKO()                 # create GEKKO model
print(m.path)               # show source file path
m.open_folder()
# test application
u = m.FV(value=5,name='u')  # define fixed value
x = m.SV(name='state')      # define state variable
m.Equation(x==u)            # define equation
m.options.COLDSTART = 1     # coldstart option
m.options.DIAGLEVEL = 0     # diagnostic level (0-10)
m.options.MAX_ITER = 500    # adjust maximum iterations
m.options.SENSITIVITY = 1   # sensitivity analysis
m.options.SOLVER = 1        # change solver (1=APOPT,3=IPOPT)
m.solve(disp=True)
print('x:' + str(x.value)) # print variable value
