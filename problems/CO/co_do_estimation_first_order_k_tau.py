# co_do_estimation_first_order_k_tau
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  gain and time constant estimation of a first-order process
# Type:         NLP, minimize
# Solver size:  146 variables (0 integer), 144 equations, 0 slacks
# Time points:  13
# Features:     dynamic estimation; differential equations; L1-norm objective; nonlinear equations
# Reference:    16.867500543, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/do/index.php/Main/DynamicEstimation
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/do/index.php/Main/DynamicEstimation
# estimate gain and time constant (MHE)
from gekko import GEKKO
import numpy as np

m = GEKKO()

m.time = [0,1,2,3,5,8,12,17,23,30,38,48,60]
p_meas = [0,0,0,100,100,100,100,\
          100,100,100,100,100,100]
v_meas = [0,0,0,0,18.13,39.35,59.34,75.34,\
          86.47,93.28,96.98,98.89,99.67]

mass = 500 # kg

b = m.FV(20,lb=1e-5,ub=100)  # resistive coefficient (N-s/m)
K = m.FV(0.8) # gain (m/s-%pedal)
b.STATUS=1; K.STATUS=1 # adjustable by optimizer

p = m.Param(p_meas,lb=0,ub=100)
v = m.CV(v_meas); v.FSTATUS = 1
tau = m.Intermediate(mass/b)

m.Equation(tau*v.dt()==-v + K*p)

m.options.IMODE = 5
m.options.NODES = 3
m.options.SOLVER= 1

m.solve()

print('')
print('Solution: ')
print('K: ' + str(K.value[0]))
print('b: ' + str(b.value[0]))
