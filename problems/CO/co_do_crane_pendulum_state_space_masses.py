# co_do_crane_pendulum_state_space_masses
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  overhead crane with pendulum load, state-space form, several masses
# Type:         NLP, minimize
# Solver size:  6,100 variables (0 integer), 6,000 equations, 0 slacks
# Time points:  101
# Features:     dynamic optimization; Gekko objects: lti; 3 solves in sequence
# Reference:    0.00017438847008, local (the published script with its own solver choice, last solve)
# Checked:      solvers differ
# Source:       https://apmonitor.com/do/index.php/Main/ControlTypes
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/do/index.php/Main/ControlTypes
# crane pendulum state-space for several masses (OPTCTRL)
import numpy as np
from gekko import GEKKO
import matplotlib.pyplot as plt

mass = [2,5,10]
nm = len(mass)
plt.figure()

for j in range(len(mass)):
    m1 = 10
    m2 = mass[j]
    eps = m2/(m1+m2)
    A = np.array([[0,1,0,0],
                 [0,0,eps,0],
                 [0,0,0,1],
                 [0,0,-1,0]])
    B = np.array([[0],
                 [1],
                 [0],
                 [-1]])
    C = np.identity(4)

    m = GEKKO()
    x,y,u = m.state_space(A,B,C,D=None)
    m.time = np.linspace(0,8,101)
    fn = [0 if m.time[i]<6.2 else 1 for i in range(101)]      
    final = m.Param(value=fn)
    u[0].status = 1
    m.Minimize(final * ((y[0]-1)**2 + y[1]**2 + y[2]**2 + y[3]**2))    
    m.options.IMODE = 6
    m.solve()

    plt.subplot(len(mass),1,j+1)
    plt.ylabel(f'Ball={mass[j]} kg')
    plt.plot(m.time,y[0], label = r"Position ($y$)")
    plt.plot(m.time,y[1], label = r"Velocity ($v=\dot y$)")
    plt.plot(m.time,y[2], label = r"Angle ($\theta$)")
    plt.plot(m.time,y[3], label = r"Ang Vel ($q=\dot \theta$)")
    plt.plot(m.time,u[0], label = r"Force Input ($u$)")
    plt.legend(loc=1)
plt.show()
