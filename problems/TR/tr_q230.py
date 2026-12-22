# tr_q230
#
# Set:          TR, Gekko documentation examples (set N7)
# Application:  moving horizon estimation
# Type:         NLP, minimize
# Solver size:  552 variables (0 integer), 550 equations, 0 slacks
# Time points:  51
# Features:     dynamic estimation; differential equations; L1-norm objective; quadratic constraints
# Reference:    4.6465360672, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       gekko/docs/llm/train.jsonl line 230
#
# The rest of the file is the published script, unchanged.
from gekko import GEKKO
import numpy as np
# Estimator Model
m = GEKKO()
nt=51 # number of time steps
m.time = np.linspace(0,10,nt)
# input steps
u_meas = np.zeros(nt)
# simulated measurements
y_meas = (np.random.rand(nt)-0.5)*0.2
# Parameters
m.u = m.MV(value=u_meas) #input
m.K = m.FV(value=1, lb=1, ub=3)    # gain
m.tau = m.FV(value=5, lb=1, ub=10) # time constant
# Variables
m.x = m.SV() #state variable
m.y = m.CV(value=y_meas) #measurement
# Equations
m.Equations([m.tau * m.x.dt() == -m.x + m.u, 
             m.y == m.K * m.x])
# Options
m.options.IMODE = 5 #MHE
m.options.EV_TYPE = 1
# STATUS = 0, optimizer doesn't adjust value
# STATUS = 1, optimizer can adjust
m.u.STATUS = 0
m.K.STATUS = 1
m.tau.STATUS = 1
m.y.STATUS = 1
# FSTATUS = 0, no measurement
# FSTATUS = 1, measurement used to update model
m.u.FSTATUS = 1
m.K.FSTATUS = 0
m.tau.FSTATUS = 0
m.y.FSTATUS = 1
# DMAX = maximum movement each cycle
m.K.DMAX = 2.0
m.tau.DMAX = 4.0
# MEAS_GAP = dead-band for measurement / model mismatch
m.y.MEAS_GAP = 0.25
# solve
m.solve(disp=True)
