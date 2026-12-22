# ex_hw_cruisecontrol
#
# Set:          EX, Gekko repository examples (set N7)
# Application:  vehicle cruise control
# Type:         LP, minimize
# Solver size:  360 variables (0 integer), 320 equations, 0 slacks
# Time points:  41
# Features:     dynamic optimization; differential equations; L1-norm objective
# Reference:    2862.0130112, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       gekko/examples/hw_cruisecontrol.py
#
# The rest of the file is the published script, unchanged.
#%%Import packages
import numpy as np
from gekko import GEKKO
import matplotlib.pyplot as plt

#%% Build model

#initialize GEKKO model
m = GEKKO()

#time
m.time = np.linspace(0,20,41)

#constants
mass = 500

#Parameters
b = m.Param(value=50)
K = m.Param(value=0.8)
#Manipulated variable
p = m.MV(value=0, lb=0, ub=100)

#Controlled Variable
v = m.CV(value=0)

i = m.Intermediate(-v*b)

#Equations
m.Equation(mass*v.dt() == i + K*b*p)

#%% Tuning

#global
m.options.IMODE = 6 #control

#MV tuning
p.STATUS = 1 #allow optimizer to change
p.DCOST = 0.1 #smooth out gas pedal movement
p.DMAX = 20 #slow down change of gas pedal

#CV tuning
#setpoint
v.STATUS = 1 #add the SP to the objective
m.options.CV_TYPE = 2 #L2 norm
v.SP = 40 #set point
v.TR_INIT = 1 #setpoint trajectory
v.TAU = 5 #time constant of setpoint trajectory

#%% Solve

m.solve(disp=False)

#%% Plot solution
plt.figure()
plt.subplot(2,1,1)
plt.plot(m.time,p.value)
plt.ylabel('gas')
plt.subplot(2,1,2)
plt.plot(m.time,v.value)
plt.ylabel('velocity')
plt.xlabel('time')
